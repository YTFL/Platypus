import 'package:flutter/material.dart';

import '../../core/theme/platypus_theme.dart';
import '../../core/widgets/tactile_widgets.dart';
import '../../models/course_node.dart';
import '../../models/user_progress.dart';
import 'chat_conversation_screen.dart';

/// Modal picker listing all 5 branching text-message conversations in a Conversation Lab.
Future<void> showConversationLabSheet(
  BuildContext context, {
  required CourseNode node,
  required NodeProgress progress,
}) {
  return showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    backgroundColor: Colors.transparent,
    builder: (ctx) => _ConversationLabSheet(
      node: node,
      progress: progress,
    ),
  );
}

class _ConversationLabSheet extends StatelessWidget {
  const _ConversationLabSheet({
    required this.node,
    required this.progress,
  });

  final CourseNode node;
  final NodeProgress progress;

  @override
  Widget build(BuildContext context) {
    final completed = progress.completedLessons;
    return Container(
      margin: const EdgeInsets.fromLTRB(12, 0, 12, 12),
      padding: const EdgeInsets.fromLTRB(18, 14, 18, 18),
      decoration: BoxDecoration(
        color: PlatypusTheme.surfaceCard,
        borderRadius: BorderRadius.circular(24),
        border: Border.all(color: PlatypusTheme.borderCrisp, width: 1.2),
        boxShadow: PlatypusTheme.floatingShadow,
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Center(
            child: Container(
              width: 38,
              height: 4,
              decoration: BoxDecoration(
                color: PlatypusTheme.borderHighlight,
                borderRadius: BorderRadius.circular(999),
              ),
            ),
          ),
          const SizedBox(height: 14),
          Row(
            children: [
              Container(
                padding: const EdgeInsets.all(9),
                decoration: BoxDecoration(
                  color: PlatypusTheme.brandTealSoft,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: PlatypusTheme.brandTeal),
                ),
                child: const Icon(
                  Icons.forum_rounded,
                  size: 18,
                  color: PlatypusTheme.brandTeal,
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      node.title,
                      style: const TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                        color: PlatypusTheme.textPrimary,
                      ),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      '${completed.length}/${node.lessons.length} chats completed • Pick any topic',
                      style: const TextStyle(
                        fontSize: 12,
                        color: PlatypusTheme.textSecondary,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 14),
          Flexible(
            child: ListView.separated(
              shrinkWrap: true,
              itemCount: node.lessons.length,
              separatorBuilder: (_, _) => const SizedBox(height: 9),
              itemBuilder: (ctx, i) {
                final lesson = node.lessons[i];
                final chat = lesson.conversationChat;
                final isDone = completed.contains(lesson.lessonNumber);
                final avatar = (chat?.partnerAvatar?.isNotEmpty == true)
                    ? chat!.partnerAvatar!
                    : (chat?.partnerName.isNotEmpty == true
                        ? chat!.partnerName[0]
                        : '${lesson.lessonNumber}');
                final branches = chat?.totalEndings ?? 1;

                return TactileCard(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 13,
                    vertical: 11,
                  ),
                  radius: 15,
                  color: isDone
                      ? PlatypusTheme.successBg
                      : PlatypusTheme.surfaceElevated,
                  borderColor: isDone
                      ? PlatypusTheme.brandTeal
                      : PlatypusTheme.borderCrisp,
                  onTap: () {
                    Navigator.of(ctx).pop();
                    Navigator.of(context).push(
                      MaterialPageRoute<void>(
                        builder: (_) => ChatConversationScreen(
                          node: node,
                          lesson: lesson,
                        ),
                      ),
                    );
                  },
                  child: Row(
                    children: [
                      Container(
                        width: 38,
                        height: 38,
                        alignment: Alignment.center,
                        decoration: BoxDecoration(
                          color: isDone
                              ? PlatypusTheme.brandTeal
                              : PlatypusTheme.surfaceInset,
                          shape: BoxShape.circle,
                          border: Border.all(
                            color: isDone
                                ? PlatypusTheme.borderHighlight
                                : PlatypusTheme.borderCrisp,
                          ),
                        ),
                        child: isDone
                            ? const Icon(
                                Icons.check_rounded,
                                size: 18,
                                color: PlatypusTheme.textPrimary,
                              )
                            : Text(
                                avatar,
                                style: const TextStyle(
                                  fontSize: 14,
                                  fontWeight: FontWeight.w800,
                                  color: PlatypusTheme.brandTeal,
                                ),
                              ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              chat?.topic ?? lesson.title,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: const TextStyle(
                                fontSize: 14,
                                fontWeight: FontWeight.w800,
                                color: PlatypusTheme.textPrimary,
                              ),
                            ),
                            const SizedBox(height: 2),
                            Text(
                              chat != null
                                  ? '${chat.partnerName} • ${branches > 1 ? '$branches branches' : 'Interactive chat'}'
                                  : lesson.title,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: const TextStyle(
                                fontSize: 11.5,
                                color: PlatypusTheme.textSecondary,
                              ),
                            ),
                          ],
                        ),
                      ),
                      const Icon(
                        Icons.chevron_right_rounded,
                        color: PlatypusTheme.textMuted,
                      ),
                    ],
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
