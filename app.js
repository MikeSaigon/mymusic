const songs = [
    {
        title: "Away in the Manger",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Away in the Manger.mp3",
        cover: "images/away_in_manger.png"
    },
    {
        title: "Blue Christmas",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Blue Christmas.mp3",
        cover: "images/blue_christmas.png"
    },
    {
        title: "Christmas Time is Here",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Christmas Time is Here.mp3",
        cover: "images/christmas_time_is_here.png"
    },
    {
        title: "Ding Dong Merrily on High",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Ding Dong Merrily on High.mp3",
        cover: "images/nativity_scene.png"
    },
    {
        title: "El La Noi de La Mer",
        artist: "Classical Guitar Christmas",
        src: "wave-files/El La Noi de La Mer.mp3",
        cover: "images/nativity_scene.png"
    },
    {
        title: "Frosty the Snowman",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Frosty the Snowman.mp3",
        cover: "images/iceygutar.jpg"
    },
    {
        title: "Gavotta",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Gavotta.mp3",
        cover: "images/fireplace.jpg"
    },
    {
        title: "Have Yourself a Merry Little Christmas",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Have Yourself a Merry Little Christmas.mp3",
        cover: "images/me.JPG"
    },
    {
        title: "I'll Be Home for Christmas",
        artist: "Classical Guitar Christmas",
        src: "wave-files/I_ll Be Home for Christmas.mp3",
        cover: "images/winter_scene.png"
    },
    {
        title: "It's Beginning to Look a Lot Like Christmas",
        artist: "Classical Guitar Christmas",
        src: "wave-files/It_s Beginning to Look a Lot like Christmas.mp3",
        cover: "images/festive_abstract.png"
    },
    {
        title: "Jesu, Joy of Man's Desiring",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Jesu Joy of Man_s Desiring.mp3",
        cover: "images/cover_art_main.png"
    },
    {
        title: "Oh Come, O Come Emmanuel",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Oh Come, o come Emmanuelle.mp3",
        cover: "images/iceygutar.jpg"
    },
    {
        title: "Oh Little Town of Bethlehem",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Oh Littel Town of Bethlehem.mp3",
        cover: "images/cover_art_main.png"
    },
    {
        title: "What Child is This",
        artist: "Classical Guitar Christmas",
        src: "wave-files/What Child is This.mp3",
        cover: "images/christmas_time_is_here.png"
    },
    {
        title: "White Christmas",
        artist: "Classical Guitar Christmas",
        src: "wave-files/White Christmas 1.mp3",
        cover: "images/cover_art_main.png"
    },
    {
        title: "Prelude",
        artist: "Classical Guitar Christmas",
        src: "wave-files/Prelude.mp3",
        cover: "images/blue_christmas.png"
    }
];

const audio = document.getElementById('audio-player');
const playBtn = document.getElementById('play-btn');
const prevBtn = document.getElementById('prev-btn');
const nextBtn = document.getElementById('next-btn');
const progressContainer = document.getElementById('progress-container');
const progressBar = document.getElementById('progress-bar');
const titleEl = document.getElementById('track-title');
const artistEl = document.getElementById('artist-name');
const coverEl = document.getElementById('album-art');
const bgOverlay = document.getElementById('bg-overlay');
const currentTimeEl = document.getElementById('current-time');
const durationEl = document.getElementById('duration');
const playlistEl = document.getElementById('playlist');
const volumeSlider = document.getElementById('volume-slider');

let songIndex = 0;
let isPlaying = false;

// Initialize
function loadSong(song) {
    titleEl.innerText = song.title;
    artistEl.innerText = song.artist;
    audio.src = song.src;
    coverEl.src = song.cover;
    bgOverlay.style.backgroundImage = `url('${song.cover}')`;

    // Update active playlist item
    updateActivePlaylistItem();
}

function updateActivePlaylistItem() {
    const items = document.querySelectorAll('.playlist-item');
    items.forEach((item, index) => {
        if (index === songIndex) {
            item.classList.add('active');
        } else {
            item.classList.remove('active');
        }
    });
}

function playSong() {
    isPlaying = true;
    playBtn.innerHTML = '<i class="fa-solid fa-pause"></i>';
    document.querySelector('.player-container').classList.add('playing');
    audio.play();
}

function pauseSong() {
    isPlaying = false;
    playBtn.innerHTML = '<i class="fa-solid fa-play"></i>';
    document.querySelector('.player-container').classList.remove('playing');
    audio.pause();
}

function togglePlay() {
    if (isPlaying) {
        pauseSong();
    } else {
        playSong();
    }
}

function prevSong() {
    songIndex--;
    if (songIndex < 0) {
        songIndex = songs.length - 1;
    }
    loadSong(songs[songIndex]);
    playSong();
}

function nextSong() {
    songIndex++;
    if (songIndex > songs.length - 1) {
        songIndex = 0;
    }
    loadSong(songs[songIndex]);
    playSong();
}

function updateProgress(e) {
    const { duration, currentTime } = e.srcElement;
    const progressPercent = (currentTime / duration) * 100;
    progressBar.style.setProperty('--progress', `${progressPercent}%`);

    // Update time display
    const currentMinutes = Math.floor(currentTime / 60);
    const currentSeconds = Math.floor(currentTime % 60);
    if (currentSeconds < 10) {
        currentTimeEl.innerText = `${currentMinutes}:0${currentSeconds}`;
    } else {
        currentTimeEl.innerText = `${currentMinutes}:${currentSeconds}`;
    }

    if (duration) {
        const durationMinutes = Math.floor(duration / 60);
        const durationSeconds = Math.floor(duration % 60);
        if (durationSeconds < 10) {
            durationEl.innerText = `${durationMinutes}:0${durationSeconds}`;
        } else {
            durationEl.innerText = `${durationMinutes}:${durationSeconds}`;
        }
    }
}

function setProgress(e) {
    const width = this.clientWidth;
    const clickX = e.offsetX;
    const duration = audio.duration;
    audio.currentTime = (clickX / width) * duration;
}

function setVolume(e) {
    audio.volume = e.target.value;
}

// Populate Playlist
songs.forEach((song, index) => {
    const li = document.createElement('li');
    li.classList.add('playlist-item');
    li.innerHTML = `
        <span>${index + 1}</span>
        <i class="fa-solid fa-play"></i>
        <span>${song.title}</span>
    `;
    li.addEventListener('click', () => {
        songIndex = index;
        loadSong(songs[songIndex]);
        playSong();
    });
    playlistEl.appendChild(li);
});

// Event Listeners
playBtn.addEventListener('click', togglePlay);
prevBtn.addEventListener('click', prevSong);
nextBtn.addEventListener('click', nextSong);
audio.addEventListener('timeupdate', updateProgress);
audio.addEventListener('ended', nextSong);
progressContainer.addEventListener('click', setProgress);
volumeSlider.addEventListener('input', setVolume);

// Initial Load
loadSong(songs[songIndex]);
