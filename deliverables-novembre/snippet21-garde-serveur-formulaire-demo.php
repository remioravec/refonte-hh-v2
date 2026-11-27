<?php
/**
 * Snippet 21 — Garde serveur du formulaire de demande de demo
 * Site     : helloharel.com
 * Endpoint : POST /wp-json/hh/v1/contact
 * Pose     : Code Snippets, execution « Partout », priorite par defaut
 *
 * ---------------------------------------------------------------------------
 * POURQUOI
 * ---------------------------------------------------------------------------
 * Le formulaire de /contact/ porte quatre controles anti-bot :
 *   1. un honeypot « hh_zc7 » ;
 *   2. une garde temporelle « loaded_at » (moins de 2 s = refus) ;
 *   3. nom, email et societe obligatoires ;
 *   4. un telephone francais a dix chiffres.
 *
 * Les quatre vivent UNIQUEMENT dans le JavaScript de la page, dans
 * submitContactForm(). Pire, « loaded_at » est explicitement retire du
 * payload avant l'envoi, donc le serveur ne peut meme pas le lire.
 *
 * L'endpoint REST est public et accepte n'importe quel JSON. Un bot qui
 * poste directement dessus contourne les quatre controles d'un seul coup.
 *
 * C'est exactement ce qui s'est produit le 23/11/2026 : trois soumissions
 * a 07h28, 14h46 et 20h10, depuis l'IP 65.108.225.106 (datacenter Hetzner),
 * avec un telephone +79888882717. Chaque soumission a declenche une
 * notification PHPMailer vers le contact Hello Harel, en copie a deux
 * adresses, envoyee via le compte Google d'administration@remi-oravec.fr.
 *
 * ---------------------------------------------------------------------------
 * CE QUE FAIT CE CODE
 * ---------------------------------------------------------------------------
 * Il applique cote serveur EXACTEMENT les regles que le formulaire impose
 * deja cote client. Rien de plus.
 *
 * C'est la propriete qui compte : par construction, aucun visiteur passant
 * par le vrai formulaire ne peut etre bloque, puisqu'il doit DEJA satisfaire
 * ces regles pour que le bouton accepte d'envoyer. Le risque de perdre un
 * lead est nul, et il n'y a aucun captcha.
 *
 * Il ne modifie pas le handler existant : il s'interpose avant lui par
 * rest_pre_dispatch. Desactiver ce snippet rend le site a son etat actuel.
 *
 * La garde temporelle (controle 2) n'est pas reprise : « loaded_at » etant
 * retire du payload cote client, un humain l'enverrait toujours absente.
 * La reprendre bloquerait tout le monde. Elle reste donc cote JS seul.
 */

add_filter(
	'rest_pre_dispatch',
	function ( $resultat, $serveur, $requete ) {

		// On ne touche qu'a la route du formulaire, en POST.
		if ( false === strpos( (string) $requete->get_route(), '/hh/v1/contact' ) ) {
			return $resultat;
		}
		if ( 'POST' !== $requete->get_method() ) {
			return $resultat;
		}

		$params = $requete->get_json_params();
		if ( ! is_array( $params ) ) {
			$params = $requete->get_params();
		}
		if ( ! is_array( $params ) ) {
			$params = array();
		}

		$lire = function ( $cle ) use ( $params ) {
			if ( ! isset( $params[ $cle ] ) || ! is_scalar( $params[ $cle ] ) ) {
				return '';
			}
			return trim( (string) $params[ $cle ] );
		};

		// --- Controle 1 : honeypot -------------------------------------------
		// Un humain ne voit pas ce champ (aria-hidden, tabindex -1). S'il est
		// rempli, c'est un robot. On renvoie un succes : inutile de lui
		// apprendre qu'il a ete repere, il adapterait sa charge.
		if ( '' !== $lire( 'hh_zc7' ) ) {
			return rest_ensure_response( array( 'success' => true ) );
		}

		// --- Controle 2 : champs obligatoires --------------------------------
		foreach ( array( 'name', 'email', 'company' ) as $champ ) {
			if ( '' === $lire( $champ ) ) {
				return new WP_Error(
					'hh_champ_manquant',
					'Merci de renseigner votre nom, votre email et le nom de votre societe.',
					array( 'status' => 422 )
				);
			}
		}

		// --- Controle 3 : email syntaxiquement valide ------------------------
		if ( ! is_email( $lire( 'email' ) ) ) {
			return new WP_Error(
				'hh_email_invalide',
				'Cette adresse email ne semble pas valide.',
				array( 'status' => 422 )
			);
		}

		// --- Controle 4 : telephone francais a dix chiffres ------------------
		// Normalisation identique au JS : on retire espaces, points, tirets,
		// parentheses et barres obliques, puis on ramene +33 et 0033 a 0.
		$tel = preg_replace( '/[\s.\-()\/]/', '', $lire( 'phone' ) );
		$tel = preg_replace( '/^\+33/', '0', (string) $tel );
		$tel = preg_replace( '/^0033/', '0', (string) $tel );

		if ( ! preg_match( '/^0[1-9][0-9]{8}$/', (string) $tel ) ) {
			return new WP_Error(
				'hh_telephone_invalide',
				"Merci d'indiquer un numero de telephone a dix chiffres, par exemple 06 12 34 56 78.",
				array( 'status' => 422 )
			);
		}

		// Tout est conforme : le handler existant prend la suite, inchange.
		return $resultat;
	},
	10,
	3
);
