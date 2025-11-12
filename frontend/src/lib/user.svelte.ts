class userClass {
	username = $state();
    logged = $state();
	email = $state();
	uuid = $state()

	constructor() {

	}

	init(data: { verified: boolean, username: string, email: string, uuid: number, admin: boolean }) {
		if(data.verified) {
			this.username = data.username;
			this.email = data.email;
			this.logged = data.verified;
			this.uuid = data.uuid
		} else {
			this.logged = false;
		}
	}

	setUsername(username: string) {
		this.username = username;
	}

	setLogged(logged: boolean) {
		this.logged = logged;
	}

	getEmail = () => {
		return this.email;
	}	

	setEmail(email: string) {
		this.email = email;
	}

	getLogged = () => {
		return this.logged;
	}
    
    getUsername = () => {
		return this.username;
	}

	reset() {
		this.username = '';
        this.logged = false;
	}
}

export const user = new userClass();