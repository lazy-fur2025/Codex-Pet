Create one horizontal animation strip for ChatGPT pet `s-r`, state `running`.

Use the attached canonical base for identity. Use the attached layout guide only for slot count, spacing, centering, and padding; do not draw the guide.

Output exactly 6 full-body frames in one left-to-right row on flat pure green #00FF00. Treat the row as 6 invisible equal-width slots: one centered complete pose per slot, evenly spaced, with no overlap, clipping, empty slots, labels, or borders.

Identity: same pet in every frame: $hatch-pet
根据上传参考图做桌宠，但改成贴纸风 Q 版全身，不要写实、不要沙发。

名称：世儿
id：S.R

必须保留：白橙黑三花发型（大色块）、玳瑁猫耳、紫色眼睛、紫色宽松卫衣、三花环纹长尾、爪足。
斑纹在所有帧保持同一位置。卫衣始终盖住腿根。禁止裸露、禁止文字、禁止房间背景。

官方九行，192×208：
0 idle 原地踏步/眨眼
1 running-right 向右跑，帽子轻晃
2 running-left 向左跑
3 waving 挥爪
4 jumping 起跳
5 failed 耳倒或把帽子扣上
6 waiting 抱臂等你
7 running 原地敲键盘，禁止跑步
8 review 托腮检查

先确认主形象，再出动作。. Preserve silhouette, face, proportions, markings, palette, material, style, and props.
Style: Pet-safe sprite: compact full-body mascot, readable in a 192x208 cell, clear silhouette, simple face, stable palette/materials, and crisp edges for chroma-key extraction. Style `sticker`: Polished sticker mascot with bold clean shapes, crisp outline, flat colors, and minimal highlight detail.
Animation continuity: keep apparent pet scale and baseline stable within the row unless the state itself intentionally changes vertical position, such as `jumping`. Move the pose within the slot instead of redrawing the pet larger or smaller frame to frame.

State action: Working loop: focused active-task processing, thinking, typing, scanning, or effortful concentration; not literal foot-running, jogging, sprinting, treadmill motion, raised knees, long steps, pumping arms, or directional travel.

State requirements:
- Show the pet actively working or processing, as if running a task: focused posture, busy hands or paws, purposeful bobbing, thinking motion, tool or prop motion only if already part of the pet identity, or other non-locomotion activity.
- Do not show literal foot-running, jogging, sprinting, treadmill motion, raised knees, long steps, pumping arms, directional travel, speed lines, dust clouds, floor shadows, motion trails, or detached motion effects.

Clean extraction: crisp opaque edges, safe padding, no scenery, text, guide marks, checkerboard, shadows, glows, motion blur, speed lines, dust, detached effects, stray pixels, or chroma-key colors inside the pet.
