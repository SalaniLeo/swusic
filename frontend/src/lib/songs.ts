export async function getMusic(fetch: Function) {
    try {
        const response = await fetch("/music/songs");
        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }
}

export async function getSong(name: String) {
    try {
        const response = await fetch(`/music/songs/get`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }
}