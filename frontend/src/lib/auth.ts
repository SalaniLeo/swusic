export async function validateSession(backendUrl: string, cookies: { get: (arg0: string) => any; }) {
    try {
        const response = await fetch(`${backendUrl}/api/validate`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${cookies.get('session')}`,
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            return { verified: false };
        }

        return await response.json();
    } catch (error) {
        return { error };
    }
}

export async function doCreateUser(fetch: any) {
    try {
        const response = await fetch("/auth/docreate");
        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }
}

export async function fetchLogin(username: string, password: string) {
    return await fetch('/auth/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            username: username,
            password: password
    })});
}

export async function fetchRegister(username: string, email: string, password: string) {
    return await fetch('/auth/register', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            username: username,
            email: email,
            password: password
    })});
}

export async function verifyPassword(username: string, password: string) {
    return await fetch('/auth/verify', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            username: username,
            password: password
    })});
}