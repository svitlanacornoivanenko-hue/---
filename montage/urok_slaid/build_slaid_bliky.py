# Горизонтальний слайд без рамок: зліва схема кутів ламп, справа бліки — кожне на всю половину кадру
import os, subprocess
D=os.path.dirname(os.path.abspath(__file__))
fc=("[0:v]crop=1290:1451:0:380,scale=960:1080:flags=lanczos,fps=30,setsar=1[l];"
    "[1:v]tpad=stop_mode=clone:stop_duration=10,crop=1080:1215:0:40,scale=960:1080:flags=lanczos,fps=30,setsar=1[r];"
    "[l][r]hstack=2,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/skhema_svitla_ekran.mp4','-i',f'{D}/bliky.mp4','-filter_complex',fc,'-map','[v]','-map','0:a?',
  '-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','192k','-t','13.73','-movflags','+faststart',f'{D}/slaid_skhema_bliky.mp4'],check=True)
print('ok')
