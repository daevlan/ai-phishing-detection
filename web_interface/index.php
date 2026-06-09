<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Boîte de Réception - IA Anti-Phishing</title>
    
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
    
    <link rel="stylesheet" href="css/style.css">
</head>
<body>

<div class="mailbox-app container-fluid p-0">
    <div class="row g-0 h-100">
        
        <div class="col-md-4 sidebar-emails d-flex flex-column justify-content-between">
            <div>
                <div class="sidebar-header fs-5">
                    <i class="bi bi-inbox-fill"></i> Boîte de réception (IA-Protected)
                </div>
                
                <div id="mail-1" class="email-item" onclick="openEmail(1)">
                    <div class="d-flex justify-content-between align-items-center">
                        <span class="sender text-dark fw-bold"><i class="bi bi-bank text-secondary me-2"></i>Banque Populaire</span>
                        <span class="badge bg-danger-subtle text-danger rounded-pill fs-7">Urgent</span>
                    </div>
                    <div class="subject text-muted text-truncate mt-1">⚠️ ALERTE : Activité suspecte sur votre compte</div>
                </div>
                
                <div id="mail-2" class="email-item" onclick="openEmail(2)">
                    <div class="d-flex justify-content-between align-items-center">
                        <span class="sender text-dark fw-bold"><i class="bi bi-google text-secondary me-2"></i>Google Workspace</span>
                    </div>
                    <div class="subject text-muted text-truncate mt-1">Rapport de sécurité mensuel de votre compte</div>
                </div>
                
                <div id="mail-3" class="email-item" onclick="openEmail(3)">
                    <div class="d-flex justify-content-between align-items-center">
                        <span class="sender text-dark fw-bold"><i class="bi bi-film text-secondary me-2"></i>Netflix France</span>
                    </div>
                    <div class="subject text-muted text-truncate mt-1">Rappel : Votre abonnement va être suspendu</div>
                </div>
            </div>

            <div class="sidebar-stats">
                <div class="fw-bold text-light mb-1"><i class="bi bi-cpu-fill me-1 text-primary"></i> Métriques Globales IA</div>
                <div class="d-flex justify-content-between">
                    <span>Analyses effectuées :</span>
                    <strong id="countAnalyzed" class="text-white">5</strong>
                </div>
                <div class="d-flex justify-content-between">
                    <span>Menaces interceptées :</span>
                    <strong id="countBlocked" class="text-danger">2</strong>
                </div>
            </div>
        </div>

        <div class="col-md-8 email-view">
            <div class="email-card p-4">
                <h3 id="viewSubject" class="fw-bold text-dark mb-3">Sélectionnez un message</h3>
                
                <div class="email-meta d-flex justify-content-between align-items-center text-secondary mb-4 pb-3 border-bottom">
                    <div id="viewSenderContainer">
                        <i class="bi bi-person-circle me-1"></i> <span id="viewSender" class="fw-semibold">...</span>
                    </div>
                    <div>
                        <i class="bi bi-clock me-1"></i> <span id="viewDate">...</span>
                    </div>
                </div>
                
                <div id="viewBody" class="email-body text-dark fs-6 mb-4" style="min-height: 150px;">
                    Cliquez sur un e-mail à gauche pour charger sa simulation.
                </div>
                
                <div id="iaAlertBox" class="ia-alert-box p-4 shadow-sm"></div>
            </div>
        </div>

    </div>
</div>

<div id="welcomeToast" class="custom-toast">
    <i class="bi bi-shield-fill-check text-success fs-4"></i>
    <div>
        <strong>Protection active</strong><br>
        L'analyse des emails par IA est opérationnelle.
    </div>
</div>

<script src="js/app.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>