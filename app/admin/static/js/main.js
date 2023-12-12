// // 获取音频元素
// var audio = document.createElement('audio');
// audio.controls = 'controls';
// audio.preload = 'auto';
// audio.src = 'blog/static/music/test.mp3';
//
//
// // 切换音频播放状态的函数
// function toggleAudio() {
//     if (audio.paused) {
//         // 如果音频是暂停状态，点击后播放
//         audio.play();
//     } else {
//         // 如果音频正在播放，点击后暂停
//         audio.pause();
//     }
// }
//
// // 将音频元素添加到文档中
// document.body.appendChild(audio);

var audio = document.createElement('audio');
  audio.controls = 'controls';
  audio.preload = 'auto';

  // 定义歌曲列表
  var playlist = [
    'blog/static/music/test.mp3',
    'blog/static/music/test2.mp3',
    'blog/static/music/test3.mp3',
    'blog/static/music/test4.mp3',
    'blog/static/music/test5.mp3',
    'blog/static/music/test6.mp3',
    'blog/static/music/test7.mp3',
    // 添加更多歌曲路径
  ];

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