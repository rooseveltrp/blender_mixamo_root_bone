# Mixamo Root Bone for Blender

Hi there! This is a simple little plugin I made to help with Mixamo rigs in Blender.

If you've ever downloaded a character from Mixamo, you know they usually come without a root bone, which can be a pain for game engines (e.g. Unreal Engine) animation retargeting or advanced animation. This tool fixes that in one click!

## How to Install

1.  Download the `mixamo_root_bone.py` file.
2.  Open Blender.
3.  Go to **Edit > Preferences > Add-ons**.
4.  Click **Install...** and pick the file you downloaded.
5.  Check the box next to **Rigging: Mixamo Root Bone** to turn it on.

## How to Use

1.  Import your Mixamo character (FBX).
2.  Select the armature (the skeleton).
3.  Click the **Mixamo** tab.
4.  Hit **Add Root Bone**.

![Guide](images/Guide.png)

That's it! It will add a root bone at the center (0,0,0) and parent the hips to it.

## Results

![Blender Before](images/Blender_Before.png)
![Blender After](images/Blender_After.png)
![Unreal Engine Result](images/Unreal_Engine_With_RootBone.png)

## Root Bone Issue Fixed

https://github.com/user-attachments/assets/fb0d4f79-c306-4dbc-90e6-6a6a8bce3326

## License

This tool is free for you to use for your own personal projects. However, it is **not** for commercial use. Please check the `LICENSE.md` file for details.
