import sys
from PyQt5.QtCore import Qt,QFileInfo,QUrl,QTimer,QTime
from PyQt5.QtMultimedia import QMediaPlayer,QMediaContent
from PyQt5.QtMultimediaWidgets import QVideoWidget
from PyQt5.QtWidgets import (QWidget,QApplication,QListWidget,QLabel,QHBoxLayout,QVBoxLayout,
                             QSlider,QPushButton,QComboBox,QFileDialog,QListWidgetItem)

class MP3_Player(QWidget):
    def __init__(self):
        super().__init__()
        self.songname_index = 0
        self.ui_init()
        self.slot_init()

    def ui_init(self):
        self.setWindowTitle("视频播放器")

        self.song_list = QListWidget(self)
        self.song_list.setMaximumWidth(150)

        self.video_widget = QVideoWidget(self)

        self.video_hbox = QHBoxLayout()
        self.video_hbox.addWidget(self.song_list)
        self.video_hbox.addWidget(self.video_widget)

        self.name_lab = QLabel("视频名称",self)
        self.time_lab = QLabel("00:00/00:00",self)

        self.label_layout = QHBoxLayout()
        self.label_layout.addWidget(self.name_lab)
        self.label_layout.addWidget(self.time_lab)

        self.player_slider = QSlider(self)
        self.player_slider.setValue(0)
        self.player_slider.setOrientation(Qt.Horizontal)

        self.play_btn = QPushButton("播放",self)
        self.choose_btn = QPushButton("选择文件",self)
        self.pre_btn = QPushButton("<-",self)
        self.next_btn = QPushButton("->",self)

        self.play_combox = QComboBox(self)
        item_value = ["单曲循环","顺序播放","随机播放"]
        self.play_combox.addItems(item_value)

        self.volume_slider = QSlider(self)
        self.volume_slider.setRange(0,100)
        self.volume_slider.setValue(30)
        self.volume_slider.setOrientation(Qt.Horizontal)

        self.btn_layout = QHBoxLayout()
        self.btn_layout.addWidget(self.play_btn)
        self.btn_layout.addWidget(self.choose_btn)
        self.btn_layout.addWidget(self.pre_btn)
        self.btn_layout.addWidget(self.next_btn)
        self.btn_layout.addWidget(self.play_combox)
        self.btn_layout.addWidget(self.volume_slider)

        self.vbox = QVBoxLayout()
        self.vbox.addLayout(self.video_hbox)
        self.vbox.addLayout(self.label_layout)
        self.vbox.addWidget(self.player_slider)
        self.vbox.addLayout(self.btn_layout)

        self.setLayout(self.vbox)

        self.MP3_Player = QMediaPlayer(self)

    def slot_init(self):
        self.play_btn.clicked.connect(self.play_btn_slot)
        self.choose_btn.clicked.connect(self.choose_btn_slot)

        self.MP3_Player.positionChanged.connect(self.update_playslider_value)
        self.MP3_Player.durationChanged.connect(self.update_playslider_range)

        self.player_slider.sliderMoved.connect(self.update_player_position)

        self.volume_slider.sliderMoved.connect(self.update_player_volume)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_showtime_slot)

    def play_btn_slot(self):
        if self.play_btn.text() == "播放":
            self.timer.start(1000)
            self.MP3_Player.play()
            self.play_btn.setText("暂停")
        else:
            self.timer.stop()
            self.MP3_Player.pause()
            self.play_btn.setText("播放")

    def choose_btn_slot(self):
        self.music_path = QFileDialog.getOpenFileName(self,"选择歌曲","./","视频(*.avi)")[0]
        self.music_name = QFileInfo(self.music_path).fileName()
        self.song_list.addItem(QListWidgetItem(self.music_name))
        self.name_lab.setText(self.music_name)
        self.MP3_Player.setMedia(QMediaContent(QUrl(self.music_path)))

        self.MP3_Player.setVideoOutput(self.video_widget)

        self.startTimer(1000)

    def timerEvent(self,a0):
        if self.songname_index == len(self.music_name):
            self.songname_index = 0
        else:
            self.songname_index += 1
            self.name_lab.setText(self.music_name[self.songname_index:])

    def update_showtime_slot(self):
        cur_playtime = self.MP3_Player.position()
        music_time = self.MP3_Player.duration()

        cur_playtime_str = QTime(0,0,0,0).addMSecs(cur_playtime).toString("mm:ss")
        music_time_str = QTime(0,0,0,0).addMSecs(music_time).toString("mm:ss")

        self.time_lab.setText(cur_playtime_str + "/" + music_time_str)

    def update_playslider_value(self,position):
        self.player_slider.setValue(position)

    def update_playslider_range(self,duration):
        self.player_slider.setRange(0,duration)

    def update_player_position(self,position):
        self.MP3_Player.setPosition(position)

    def update_player_volume(self,position):
        self.MP3_Player.setVolume(position)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MP3_Player()
    w.show()
    sys.exit(app.exec_())
