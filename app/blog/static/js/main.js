
var audio = document.createElement('audio');
audio.controls = 'controls';
audio.preload = 'auto';


// 当前播放的歌曲索引
var currentSongIndex = 0;

// 设置初始歌曲
audio.src = playlist[currentSongIndex];

// 切换音频播放状态的函数
function toggleAudio() {
    if (audio.paused) {
        audio.play();
    } else {
        audio.pause();
    }
}

// 播放上一首的函数
function playPrevious() {
    if (currentSongIndex > 0) {
        currentSongIndex--;
    } else {
        currentSongIndex = playlist.length - 1;
    }
    audio.src = playlist[currentSongIndex];
    audio.play();
}

// 播放下一首的函数
function playNext() {
    if (currentSongIndex < playlist.length - 1) {
        currentSongIndex++;
    } else {
        currentSongIndex = 0;
    }
    audio.src = playlist[currentSongIndex];
    audio.play();
}

// 随机播放
function playRandom() {
    var randomIndex = Math.floor(Math.random() * playlist.length);
    currentSongIndex = randomIndex;
    audio.src = playlist[currentSongIndex];
    audio.play();
}

// 将音频元素添加到文档中
document.body.appendChild(audio);