import { json } from '@sveltejs/kit';
import { env } from '$env/dynamic/private';

export async function POST({ request, cookies }) {
    const backendUrl = env.BACKEND;

    const { name } = await request.json();

    if (!cookies.get("token")) {
        return json({ valid: false, error: 'Missing token' }, { status: 400 });
    }

    const response = await fetch(`${backendUrl}/song/${name}`, {
        method: 'POST',
        headers: {
            "Authorization": `Bearer ${cookies.get("token")}`,
            "Content-Type": "application/json",
        }
    });

    return json(await response.json());

}
