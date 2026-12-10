import loseSound from '../assets/sounds/lose.mp3';
import s1 from '../assets/sounds/s1.mp3';
import s3 from '../assets/sounds/s3.mp3';
import s4 from '../assets/sounds/s4.mp3';
import s5 from '../assets/sounds/s5.mp3';

const sounds = [s1, s3, s4, s5];

export const playRandomSound = (): Promise<void> => {

    return new Promise((resolve) => {

        const index = Math.floor(
            Math.random() * sounds.length
        );

        const audio = new Audio(sounds[index]);

        audio.volume = 0.5;

        audio.onended = () => resolve();

        audio.onerror = () => resolve();

        audio.play().catch(() => resolve());

    });
};


export const playLoseSound = () => {
    const audio = new Audio(loseSound);

    audio.volume = 0.7;

    audio.play().catch(console.error);
};

export const playWinSound = () => {
    const audio = new Audio(s5);

    audio.volume = 0.7;

    audio.play().catch(console.error);
};

