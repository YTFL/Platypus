package ytfl.platypus.app

import android.content.ActivityNotFoundException
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.provider.Settings
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import androidx.core.content.FileProvider
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.EventChannel
import io.flutter.plugin.common.MethodChannel
import java.io.File
import java.util.Locale
import java.util.UUID

class MainActivity : FlutterActivity() {
    companion object {
        private const val UPDATE_CHANNEL = "ytfl.platypus.app/update"
        private const val TTS_CHANNEL = "ytfl.platypus.app/tts"
        private const val TTS_EVENTS_CHANNEL = "ytfl.platypus.app/tts_events"
    }

    private val mainHandler = Handler(Looper.getMainLooper())
    private var tts: TextToSpeech? = null
    private var ttsReady = false
    private var ttsInitFailed = false
    private var ttsEventSink: EventChannel.EventSink? = null
    private val pendingSpeakQueue = mutableListOf<PendingSpeak>()
    private var configuredLocaleTag: String? = null
    private var configuredSpeechRate: Float? = null
    private var configuredPitch: Float? = null

    private data class PendingSpeak(
        val text: String,
        val localeTag: String,
        val speechRate: Float,
        val pitch: Float,
        val queue: Boolean,
    )

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        initTtsEngine()

        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, UPDATE_CHANNEL)
            .setMethodCallHandler { call, result ->
                when (call.method) {
                    "installAPK" -> {
                        val apkPath = call.argument<String>("apkPath")
                        if (apkPath.isNullOrBlank()) {
                            result.error("INVALID_ARGUMENTS", "APK path is required", null)
                        } else {
                            try {
                                result.success(installAPK(apkPath))
                            } catch (e: Exception) {
                                result.error("INSTALL_ERROR", e.message, null)
                            }
                        }
                    }

                    "openInstallPermissionSettings" -> {
                        try {
                            openUnknownSourcesSettings()
                            result.success(true)
                        } catch (e: Exception) {
                            result.error("SETTINGS_ERROR", e.message, null)
                        }
                    }

                    "openUrl" -> {
                        val url = call.argument<String>("url")
                        if (url.isNullOrBlank()) {
                            result.error("INVALID_ARGUMENTS", "URL is required", null)
                        } else {
                            try {
                                val intent = Intent(Intent.ACTION_VIEW, Uri.parse(url)).apply {
                                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                                }
                                startActivity(intent)
                                result.success(true)
                            } catch (e: Exception) {
                                result.error("OPEN_URL_ERROR", e.message, null)
                            }
                        }
                    }

                    else -> result.notImplemented()
                }
            }

        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, TTS_CHANNEL)
            .setMethodCallHandler { call, result ->
                when (call.method) {
                    "configure" -> {
                        val localeTag = call.argument<String>("locale") ?: "ja-JP"
                        val rate = (call.argument<Double>("speechRate") ?: 0.92).toFloat()
                        val pitch = (call.argument<Double>("pitch") ?: 1.0).toFloat()
                        result.success(configureTts(localeTag, rate, pitch))
                    }

                    "speak" -> {
                        val text = call.argument<String>("text") ?: ""
                        val localeTag = call.argument<String>("locale") ?: "ja-JP"
                        val rate = (call.argument<Double>("speechRate") ?: 0.92).toFloat()
                        val pitch = (call.argument<Double>("pitch") ?: 1.0).toFloat()
                        val queue = call.argument<Boolean>("queue") ?: false
                        if (text.isBlank()) {
                            result.success("empty")
                        } else {
                            result.success(speakText(text, localeTag, rate, pitch, queue))
                        }
                    }

                    "stop" -> {
                        pendingSpeakQueue.clear()
                        tts?.stop()
                        emitTtsEvent("idle", null)
                        result.success(true)
                    }

                    "checkLanguageAvailability" -> {
                        val localeTag = call.argument<String>("locale") ?: "ja-JP"
                        result.success(checkLocaleAvailability(localeTag))
                    }

                    "openInstallTtsData" -> {
                        result.success(openInstallTtsData())
                    }

                    "openTtsSettings" -> {
                        result.success(openTtsSettings())
                    }

                    else -> result.notImplemented()
                }
            }

        EventChannel(flutterEngine.dartExecutor.binaryMessenger, TTS_EVENTS_CHANNEL)
            .setStreamHandler(object : EventChannel.StreamHandler {
                override fun onListen(arguments: Any?, events: EventChannel.EventSink?) {
                    ttsEventSink = events
                }

                override fun onCancel(arguments: Any?) {
                    ttsEventSink = null
                }
            })
    }

    private fun initTtsEngine() {
        if (tts != null) return
        tts = TextToSpeech(applicationContext) { status ->
            if (status == TextToSpeech.SUCCESS) {
                ttsReady = true
                ttsInitFailed = false
                tts?.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
                    override fun onStart(utteranceId: String?) {
                        emitTtsEvent("speaking", utteranceId)
                    }

                    override fun onDone(utteranceId: String?) {
                        emitTtsEvent("idle", utteranceId)
                    }

                    @Deprecated("Deprecated in Java")
                    override fun onError(utteranceId: String?) {
                        emitTtsEvent("error", utteranceId)
                    }

                    override fun onError(utteranceId: String?, errorCode: Int) {
                        emitTtsEvent("error", utteranceId)
                    }
                })
                // Pre-configure Japanese locale once so the first speak() does not clip its start.
                configureTts("ja-JP", 0.92f, 1.0f)
                val queued = pendingSpeakQueue.toList()
                pendingSpeakQueue.clear()
                for (item in queued) {
                    speakText(item.text, item.localeTag, item.speechRate, item.pitch, item.queue)
                }
            } else {
                ttsReady = false
                ttsInitFailed = true
                emitTtsEvent("error", null)
            }
        }
    }

    private fun emitTtsEvent(state: String, utteranceId: String?) {
        mainHandler.post {
            ttsEventSink?.success(
                mapOf(
                    "state" to state,
                    "utteranceId" to utteranceId,
                ),
            )
        }
    }

    private fun checkLocaleAvailability(localeTag: String): String {
        if (ttsInitFailed) return "error"
        val engine = tts
        if (engine == null || !ttsReady) return "initializing"
        val locale = Locale.forLanguageTag(localeTag)
        return when (engine.isLanguageAvailable(locale)) {
            TextToSpeech.LANG_AVAILABLE,
            TextToSpeech.LANG_COUNTRY_AVAILABLE,
            TextToSpeech.LANG_COUNTRY_VAR_AVAILABLE -> "available"
            TextToSpeech.LANG_MISSING_DATA -> "missing_data"
            else -> "unsupported"
        }
    }

    private fun configureTts(localeTag: String, rate: Float, pitch: Float): String {
        if (ttsInitFailed) return "error"
        val engine = tts
        if (engine == null || !ttsReady) {
            initTtsEngine()
            return "initializing"
        }
        val clampedRate = rate.coerceIn(0.3f, 2.0f)
        val clampedPitch = pitch.coerceIn(0.5f, 2.0f)

        var langStatus = "available"
        if (configuredLocaleTag != localeTag) {
            val locale = Locale.forLanguageTag(localeTag)
            val langResult = engine.setLanguage(locale)
            langStatus = when (langResult) {
                TextToSpeech.LANG_AVAILABLE,
                TextToSpeech.LANG_COUNTRY_AVAILABLE,
                TextToSpeech.LANG_COUNTRY_VAR_AVAILABLE -> {
                    configuredLocaleTag = localeTag
                    "available"
                }
                TextToSpeech.LANG_MISSING_DATA -> "missing_data"
                else -> "unsupported"
            }
        }
        if (configuredSpeechRate != clampedRate) {
            engine.setSpeechRate(clampedRate)
            configuredSpeechRate = clampedRate
        }
        if (configuredPitch != clampedPitch) {
            engine.setPitch(clampedPitch)
            configuredPitch = clampedPitch
        }
        return langStatus
    }

    private fun speakText(
        text: String,
        localeTag: String,
        rate: Float,
        pitch: Float,
        queue: Boolean = false,
    ): String {
        if (ttsInitFailed) return "error"
        val engine = tts
        if (engine == null || !ttsReady) {
            if (!queue) pendingSpeakQueue.clear()
            pendingSpeakQueue.add(PendingSpeak(text, localeTag, rate, pitch, queue))
            initTtsEngine()
            return "queued"
        }
        val status = configureTts(localeTag, rate, pitch)
        if (status == "missing_data" || status == "unsupported") {
            return status
        }
        val utteranceId = UUID.randomUUID().toString()
        val queueMode = if (queue) TextToSpeech.QUEUE_ADD else TextToSpeech.QUEUE_FLUSH
        val res = engine.speak(text, queueMode, null, utteranceId)
        return if (res == TextToSpeech.SUCCESS) "speaking" else "error"
    }

    private fun openInstallTtsData(): Boolean {
        return try {
            val intent = Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }
            startActivity(intent)
            true
        } catch (_: Exception) {
            openTtsSettings()
        }
    }

    private fun openTtsSettings(): Boolean {
        return try {
            val intent = Intent("com.android.settings.TTS_SETTINGS").apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }
            startActivity(intent)
            true
        } catch (_: Exception) {
            false
        }
    }

    private fun openUnknownSourcesSettings() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val intent = Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES).apply {
                data = Uri.parse("package:$packageName")
                flags = Intent.FLAG_ACTIVITY_NEW_TASK
            }
            startActivity(intent)
        }
    }

    private fun installAPK(apkPath: String): String {
        val file = File(apkPath)
        if (!file.exists()) {
            throw Exception("APK file not found: $apkPath")
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O &&
            !packageManager.canRequestPackageInstalls()
        ) {
            openUnknownSourcesSettings()
            return "permission_required"
        }

        val uri: Uri = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
            FileProvider.getUriForFile(
                this,
                "${packageName}.fileprovider",
                file,
            )
        } else {
            Uri.fromFile(file)
        }

        val intent = Intent(Intent.ACTION_VIEW).apply {
            setDataAndType(uri, "application/vnd.android.package-archive")
            addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        }

        return try {
            val chooser = Intent.createChooser(intent, "Install update")
            chooser.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            startActivity(chooser)
            "installer_started"
        } catch (_: ActivityNotFoundException) {
            "installer_not_found"
        }
    }

    override fun onDestroy() {
        tts?.stop()
        tts?.shutdown()
        tts = null
        super.onDestroy()
    }
}
