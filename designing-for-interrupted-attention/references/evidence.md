# Evidence and limits

The studies motivate the design rules; they do not validate the UI patterns for people with ADHD. WCAG criteria are web accessibility requirements, not ADHD efficacy evidence.

## Make returning cheap

- **ADHD task management.** In interviews, 22 adults with self-reported diagnoses or strong ADHD self-identification described using calendars, alarms, and lists to offload memory, as well as anxiety around planning and self-blame after lapses. Reminders could fade into the background. The follow-up gathered reactions to concepts, not outcomes from a working interface. Chen, Meng & Nie (2026), [“Not Just Me and My To-Do List”: Understanding Challenges of Task Management for Adults with ADHD and the Need for AI-Augmented Social Scaffolds](https://doi.org/10.1145/3816978), [author version](https://arxiv.org/html/2603.17258v1), §§3, 4.1.2, 4.5, 8.
- **Planning and remembering.** In a delayed-intention task, 45 adults with ADHD not taking stimulants made less elaborate plans and scored lower on subtask switching than 45 matched controls. Plan recall, self-initiation, and plan adherence did not differ significantly at the corrected threshold. Fuermaier et al. (2013), [Complex Prospective Memory in Adults with Attention Deficit Hyperactivity Disorder](https://doi.org/10.1371/journal.pone.0058338), Results, “Performance in Complex Prospective Memory,” Table 2.
- **Last-action cues.** In a controlled simulation with 44 university students, an arrow marking the last action reduced the delay to the first action after an interruption, relative to each participant's normal pace. Restoring the cursor location showed no detectable benefit over no added cue. Trafton, Altmann & Brock (2005), [Huh, What Was I Doing? How People Use Environmental Cues after an Interruption](https://doi.org/10.1177/154193120504900354), [author copy](https://gregtrafton.com/papers/trafton.hfes05_0.pdf), “Measures” and “Results and Discussion,” Fig. 4.
- **Returning to a suspended task.** In a two-week workplace deployment to 27 people, more visible suspended windows were associated with earlier returns after email or IM alerts. This was observational and measured return to a window, not the delay to the first action after it reappeared. Iqbal & Horvitz (2007), [Disruption and Recovery of Computing Tasks: Field Study, Analysis, and Directions](https://doi.org/10.1145/1240624.1240730), [full text](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/CHI_2007_Iqbal_Horvitz-1.pdf), “Deployment of Tool and Collection of Data” and “Influences of visible cues on return (H4).”
- **Interruption timing.** In a controlled experiment with 50 participants, inserting peripheral tasks mid-task slowed primary work; no slowdown was detected when they were inserted between tasks. The experiment used clear task boundaries and did not test which alerts warrant interruption. Bailey & Konstan (2006), [On the need for attention-aware systems: Measuring effects of interruption on task performance, error rate, and affective state](https://doi.org/10.1016/j.chb.2005.12.009), [full text](https://interruptions.net/literature/Bailey-CHB06_1.pdf), §§4.2, 5.1, 5.3.

Preserve recognizable context and defer avoidable interruptions. Which state to restore and how to anchor or recover a changing view are product decisions. Separately, [WCAG 2.2 SC 2.2.2 Pause, Stop, Hide](https://www.w3.org/TR/WCAG22/#pause-stop-hide) (Level A, “Auto-updating”) requires a way to pause, stop, hide, or control the frequency of information that starts updating automatically alongside other content, unless the updating is essential.

## Give each view one clear job

Sender and topic were common recall cues in the [email refinding study](#time-and-refinding). Which action to surface, what information a row needs, and whether to repeat its subject in an anchored menu are product decisions. Name the target when the origin or scope is ambiguous.

## Reveal without moving the target

- [WCAG 2.2 SC 2.5.1 Pointer Gestures](https://www.w3.org/TR/WCAG22/#pointer-gestures) (Level A) requires a single-pointer, non-path-based alternative for nonessential multipoint or path-based gestures in web content, such as a custom directional swipe to reveal row actions.
- [WCAG 2.2 SC 2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements) (Level AA) requires a single-pointer alternative without dragging, unless dragging is essential or the user agent provides the functionality and the author has not modified it. A gesture can fall under both criteria. See [Understanding SC 2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html), “The difference between path-based Pointer Gestures and Dragging.”

Both criteria apply to pointer actions interpreted by web content, not actions required to operate the browser or assistive technology. A visible tap or click control is one way to provide the alternative. Stationary neighboring rows and separate reveal and commit actions are design choices.

## Keep status and intent distinct

In 15 workplace Outlook interviews, people reported marking mail unread, flagging it, or leaving it in the inbox to return later. Two weeks of enterprise Outlook web logs from 40,000 active users showed that flags and mark-as-unread were more common for messages classed as deferred. The log definition required a reply or forward in a later session, so it missed follow-ups without such an action. Sarrafzadeh et al. (2019), [Characterizing and Predicting Email Deferral Behavior](https://doi.org/10.1145/3289600.3291028), [full text](https://arxiv.org/html/1901.04375), §§2.1, 2.3, 3.1, 3.3.

Read state alone is not a reliable task queue. Follow-up reasons, deferral controls, checkbox timing, and how to show counts and selection scope are design choices to test.

## Time and refinding

After searching their university email accounts, 21 students and researchers reported what they had remembered about the messages. Rough send time was a common cue for single-item and lookup tasks, less so for tasks spanning multiple emails. Elsweiler, Baillie & Ruthven (2008), [Exploring Memory in Email Refinding](https://doi.org/10.1145/1402256.1402260), [author manuscript](https://epub.uni-regensburg.de/22682/1/Tois2008_exploring_email.pdf), §§3.1, 3.3, 4.4 and Fig. 4. This motivates offering a time cue; the study did not compare “Yesterday” or “Last week” with exact dates.
