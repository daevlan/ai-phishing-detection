const fakeEmails = {
    1: {
        sender: "Banque Populaire <security@banque-assurance-update.com>",
        subject: "⚠️ ALERTE : Activité suspecte sur votre compte",
        date: "Aujourd'hui, 10:24",
        isVerified: false,
        body: `Cher client,<br><br>Nous avons détecté une tentative de connexion inhabituelle sur votre espace client.<br>Par mesure de sécurité, veuillez confirmer votre identité immédiatement via le bouton ci-dessous :<br><br><a href="http://secure-login-bank-validation-4742.com/update" class="detectable-link fw-bold"><i class="bi bi-shield-exclamation me-2"></i>Débloquer mon compte bancaire</a><br><br>Cordialement,<br>Le service de sécurité.`
    },
    2: {
        sender: "Google Workspace <no-reply@google.com>",
        subject: "Rapport de sécurité mensuel de votre compte",
        date: "Hier, 14:15",
        isVerified: true,
        body: `Bonjour,<br><br>Aucune faille ni connexion suspecte n'a été détectée ce mois-ci sur vos comptes d'accès.<br>Vous pouvez vérifier l'historique complet sur votre console :<br><br><a href="https://google.com" class="detectable-link fw-bold"><i class="bi bi-check-circle me-2"></i>Consulter mon compte Google</a><br><br>Merci d'utiliser nos services.`
    },
    3: {
        sender: "Netflix France <activation@netflix-reglement-frais.com>",
        subject: "Rappel : Votre abonnement va être suspendu",
        date: "03 Juin 2026",
        isVerified: false,
        body: `Bonjour,<br><br>Votre paiement mensuel a été refusé par votre banque.<br>Veuillez mettre à jour vos coordonnées de facturation pour éviter toute coupure :<br><br><a href="http://secure-login-bank-validation-5.com/update" class="detectable-link fw-bold"><i class="bi bi-credit-card me-2"></i>Mettre à jour mon moyen de paiement</a><br><br>L'équipe Netflix.`
    }
};

// Variables pour suivre l'état de nos statistiques globales
let threatsBlocked = 2; 
let linksAnalyzed = 5;

function openEmail(id) {
    document.querySelectorAll('.email-item').forEach(item => item.classList.remove('active'));
    const activeItem = document.getElementById(`mail-${id}`);
    if(activeItem) activeItem.classList.add('active');

    const email = fakeEmails[id];
    if (!email) return;
    
    document.getElementById('viewSubject').innerText = email.subject;
    
    // Ajout du badge vérifié si l'expéditeur l'est
    const senderContainer = document.getElementById('viewSender');
    if (email.isVerified) {
        senderContainer.innerHTML = `${email.sender} <span class="verified-badge ms-2"><i class="bi bi-patch-check-fill"></i> Vérifié</span>`;
    } else {
        senderContainer.innerText = email.sender;
    }
    
    document.getElementById('viewDate').innerText = email.date;
    document.getElementById('viewBody').innerHTML = email.body;

    const alertBox = document.getElementById('iaAlertBox');
    alertBox.style.display = "none";

    setTimeout(() => {
        const link = document.querySelector('.detectable-link');
        if (link) {
            link.addEventListener('click', function(e) {
                e.preventDefault();
                analyzeUrlWithIA(this.href);
            });
        }
    }, 50);
}

async function analyzeUrlWithIA(urlToTest) {
    const alertBox = document.getElementById('iaAlertBox');
    alertBox.style.display = "block";
    alertBox.className = "ia-alert-box p-4";
    alertBox.innerHTML = `<div class="d-flex align-items-center gap-3">
        <div class="spinner-border spinner-border-sm text-primary" role="status"></div>
        <span>Analyse cyber-sécurité (Modèles RandomForest & NLP en cours)...</span>
    </div>`;

    try {
        const response = await fetch('http://127.0.0.1:8000/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url: urlToTest })
        });

        const data = await response.json();
        
        // On incrémente le nombre de liens analysés globalement
        linksAnalyzed++;
        document.getElementById('countAnalyzed').innerText = linksAnalyzed;

        if (data.is_phishing) {
            threatsBlocked++;
            document.getElementById('countBlocked').innerText = threatsBlocked;

            // AMÉLIORATION : Mode Pédagogique (Surlignage des indices dans le texte)
            const emailBody = document.getElementById('viewBody');
            // On entoure le lien suspect avec notre classe CSS "phishing-clue"
            emailBody.innerHTML = emailBody.innerHTML.replace(
                'class="detectable-link', 
                'class="detectable-link phishing-clue'
            );

            alertBox.className = "ia-alert-box danger p-4 shadow-sm";
            alertBox.innerHTML = `
                <h5 class="fw-bold d-flex align-items-center gap-2"><i class="bi bi-shield-fill-x fs-4"></i> BLOCAGE DE SÉCURITÉ IA</h5>
                <p class="mb-2"><strong>Verdict :</strong> Ce lien pointe vers un domaine identifié comme malveillant (Phishing).</p>
                <p class="text-muted small"><i class="bi bi-lightbulb-fill text-warning"></i> <strong>Mode Pédagogique :</strong> L'élément suspect a été surligné en rouge dans le message.</p>
                <div class="border-top pt-2 mt-2" style="font-size: 13px; opacity: 0.85;">
                    <ul class="list-unstyled mb-3">
                        <li><i class="bi bi-link-45deg"></i> <strong>URL :</strong> <code>${data.url}</code></li>
                        <li><i class="bi bi-braces"></i> <strong>Analyse Lexicale :</strong> ${data.details.technical_module_phishing ? '❌ Anomalies structurelles' : '✅ Normal'}</li>
                        <li><i class="bi bi-chat-left-quote"></i> <strong>Analyse Sémantique :</strong> ${data.details.nlp_module_phishing ? '❌ Vocabulaire frauduleux' : '✅ Normal'}</li>
                    </ul>
                    <button class="btn btn-sm btn-outline-danger" onclick="alert('Le mail a été placé en quarantaine et signalé au RSSI de l\\'entreprise !')">
                        <i class="bi bi-exclamation-octagon-fill me-1"></i> Placer en quarantaine
                    </button>
                </div>`;
        } else {
            alertBox.className = "ia-alert-box success p-4 shadow-sm";
            alertBox.innerHTML = `
                <h5 class="fw-bold d-flex align-items-center gap-2"><i class="bi bi-shield-fill-check fs-4"></i> VALIDATION IA RÉUSSIE</h5>
                <p class="mb-0"><strong>Verdict :</strong> Aucun danger détecté. L'analyse croisée (Lexicale et NLP) valide la légitimité du domaine.</p>`;
        }
    } catch (error) {
        alertBox.className = "ia-alert-box danger p-4";
        alertBox.innerHTML = `<i class="bi bi-exclamation-triangle-fill me-2"></i> <strong>Erreur :</strong> Impossible de joindre l'API FastAPI.`;
    }
}

window.onload = function() {
    openEmail(1);
};

window.addEventListener('DOMContentLoaded', () => {
    const toast = document.getElementById('welcomeToast');
    if(toast) {
        // Fait apparaître le toast après 1 seconde
        setTimeout(() => { toast.classList.add('show'); }, 1000);
        // Le fait disparaître après 5 secondes
        setTimeout(() => { toast.classList.remove('show'); }, 5000);
    }
});