import 'dart:async';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

enum TtsPlaybackState { idle, speaking, error }

enum TtsVoiceStatus { available, missingData, unsupported, initializing, error }

/// Direct bridge to Android's built-in `TextToSpeech` engine (`ANDROID_NATIVE_TTS`).
class NativeTtsService {
  NativeTtsService._();

  static final NativeTtsService instance = NativeTtsService._();

  static const MethodChannel _channel = MethodChannel('ytfl.platypus.app/tts');
  static const EventChannel _events = EventChannel('ytfl.platypus.app/tts_events');

  StreamSubscription<dynamic>? _eventSub;
  final ValueNotifier<TtsPlaybackState> playbackState =
      ValueNotifier<TtsPlaybackState>(TtsPlaybackState.idle);

  bool get _isAndroid => !kIsWeb && Platform.isAndroid;

  void ensureListening() {
    if (!_isAndroid || _eventSub != null) return;
    _eventSub = _events.receiveBroadcastStream().listen(
      (event) {
        if (event is Map) {
          final raw = event['state'] as String? ?? 'idle';
          playbackState.value = switch (raw) {
            'speaking' => TtsPlaybackState.speaking,
            'error' => TtsPlaybackState.error,
            _ => TtsPlaybackState.idle,
          };
        }
      },
      onError: (_) {
        playbackState.value = TtsPlaybackState.idle;
      },
    );
  }

  Future<TtsVoiceStatus> checkLanguageAvailability(String locale) async {
    if (!_isAndroid) return TtsVoiceStatus.unsupported;
    try {
      final res = await _channel.invokeMethod<String>(
        'checkLanguageAvailability',
        {'locale': locale},
      );
      return _parseStatus(res);
    } catch (_) {
      return TtsVoiceStatus.error;
    }
  }

  Future<TtsVoiceStatus> configure({
    required String locale,
    required double speechRate,
    required double pitch,
  }) async {
    if (!_isAndroid) return TtsVoiceStatus.unsupported;
    ensureListening();
    try {
      final res = await _channel.invokeMethod<String>('configure', {
        'locale': locale,
        'speechRate': speechRate,
        'pitch': pitch,
      });
      return _parseStatus(res);
    } catch (_) {
      return TtsVoiceStatus.error;
    }
  }

  static final RegExp _nonAsciiScript = RegExp(r'[^\x00-\x7F]');
  static final RegExp _latinLocale = RegExp(
    r'^(en|es|de|fr|it|pt|nl|eo|pl|tr|sv|no|da|fi|id|ms)\b',
    caseSensitive: false,
  );

  /// Returns true when [text] contains script appropriate for [locale].
  /// For non-Latin courses (Japanese, Korean, Chinese, Hindi, Arabic, etc.),
  /// pure ASCII / English words, letters, and romaji are never spoken via TTS.
  static bool shouldSpeakForLocale(String text, String locale) {
    final trimmed = text.trim();
    if (trimmed.isEmpty) return false;
    if (_latinLocale.hasMatch(locale)) return true;
    return _nonAsciiScript.hasMatch(trimmed);
  }

  Future<TtsVoiceStatus> speak(
    String text, {
    required String locale,
    double speechRate = 0.92,
    double pitch = 1.0,
    bool queue = false,
  }) async {
    if (!_isAndroid) return TtsVoiceStatus.unsupported;
    ensureListening();
    if (!shouldSpeakForLocale(text, locale)) return TtsVoiceStatus.available;
    try {
      final res = await _channel.invokeMethod<String>('speak', {
        'text': text,
        'locale': locale,
        'speechRate': speechRate,
        'pitch': pitch,
        'queue': queue,
      });
      if (res == 'speaking' || res == 'queued') {
        playbackState.value = TtsPlaybackState.speaking;
        return TtsVoiceStatus.available;
      }
      return _parseStatus(res);
    } catch (_) {
      playbackState.value = TtsPlaybackState.idle;
      return TtsVoiceStatus.error;
    }
  }

  Future<void> stop() async {
    if (!_isAndroid) {
      playbackState.value = TtsPlaybackState.idle;
      return;
    }
    try {
      await _channel.invokeMethod<void>('stop');
    } catch (_) {}
    playbackState.value = TtsPlaybackState.idle;
  }

  Future<bool> openInstallTtsData() async {
    if (!_isAndroid) return false;
    try {
      return await _channel.invokeMethod<bool>('openInstallTtsData') ?? false;
    } catch (_) {
      return false;
    }
  }

  Future<bool> openTtsSettings() async {
    if (!_isAndroid) return false;
    try {
      return await _channel.invokeMethod<bool>('openTtsSettings') ?? false;
    } catch (_) {
      return false;
    }
  }

  TtsVoiceStatus _parseStatus(String? raw) {
    return switch (raw) {
      'available' || 'speaking' || 'queued' => TtsVoiceStatus.available,
      'missing_data' => TtsVoiceStatus.missingData,
      'unsupported' => TtsVoiceStatus.unsupported,
      'initializing' => TtsVoiceStatus.initializing,
      _ => TtsVoiceStatus.error,
    };
  }
}
