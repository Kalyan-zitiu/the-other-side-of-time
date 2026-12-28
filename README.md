# 时间的侧面 · The Other Side of Time

转动镜头，让同一组 2,027 个立方体从正面读作 2026、侧面读作 2027、顶面投出一颗心。

**互动雕塑**　直接打开 index.html。支持鼠标、触控、三视图和自动巡游。页面内嵌坐标和三个独立的目标点阵，载入时重算误差。无需安装依赖，无需联网。使用 WebGL 2 的设备可见金属表面，其他设备使用点阵预览。

## 怎样验证

用 Python 运行以下命令。程序会从目标点阵重新求解，输出逐面误差和 coordinates.csv。坐标采用从零开始的列号 x、从上到下的行号 row、深度 z。

~~~sh
python -m pip install numpy Pillow
python model.py
~~~

| 算法步骤 | 方块数 | 正面误差 | 侧面误差 | 俯视误差 |
| --- | ---: | ---: | ---: | ---: |
| 两个年份的视线相交 | 13,128 | 0 | 0 | 464 |
| 以爱心轮廓筛选 | 9,637 | 0 | 0 | 0 |
| 去掉重复遮挡 | 2,027 | 0 | 0 | 0 |

误差按投影点阵与目标点阵逐格异或计数。字间留白对应爱心中的分隔线。每次删减前确认三个投影格都还有别的方块覆盖。2,027 是为新年选定的停止条件，未求最小值。片中删减按空间分层演示，实际求解按固定随机种子遍历。

## 离线影片渲染

公开的是视觉代码，配音和音乐单独制作。参考环境为 Windows、Python 3.14、OpenGL 4.3、NVIDIA NVENC 和系统字体目录。字体名见 design.py 与 prep.py。以下 PowerShell 命令生成 160 秒的 4K 60 fps 无声母版。仅查看雕塑无需渲染。

~~~powershell
python -m pip install -r requirements.txt
python prep.py
$env:SIZE = "2160"
python render.py film 0 9600 film.mp4
~~~

快速检查可运行 `python render.py test 2 7 52 68 105 110 115 130 145`。程序会生成九宫格和单帧 JPEG。镜头运动见 staging.py，烟花与星尘见 effects.py，材质、光晕与色彩转换见 GLSL 文件。倒计时开始后解除静态坐标锁定。

## 部署

将仓库根目录作为 Vercel 静态站点，选择 Other，无构建步骤，入口为 index.html。

