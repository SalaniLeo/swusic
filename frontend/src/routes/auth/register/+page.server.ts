import { doCreateUser } from '$lib/auth.js';
import { redirect } from '@sveltejs/kit';

export async function load({ fetch }) {
	let doCreate = await doCreateUser(fetch);

    if (!doCreate.response) {
		redirect(301, '/auth/login');
	}

    return {};
}