from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BLEU    = RGBColor(0x1A, 0x52, 0x76)
BLEU2   = RGBColor(0x2E, 0x86, 0xC1)
VERT    = RGBColor(0x1E, 0x8B, 0x4C)
ORANGE  = RGBColor(0xE6, 0x7E, 0x22)
ROUGE   = RGBColor(0xC0, 0x39, 0x2B)
GRIS    = RGBColor(0x7F, 0x8C, 0x8D)
BLANC   = RGBColor(0xFF, 0xFF, 0xFF)
NOIR    = RGBColor(0x1A, 0x1A, 0x2E)

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def add_heading(doc, text, level, color=None):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        if color: run.font.color.rgb = color
        run.font.name = 'Arial'
    spaces = {1: (18, 6), 2: (12, 4), 3: (8, 2)}
    before, after = spaces.get(level, (6, 2))
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after  = Pt(after)
    if level == 1:
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement('w:pBdr')
        bot = OxmlElement('w:bottom')
        bot.set(qn('w:val'), 'single')
        bot.set(qn('w:sz'), '6')
        bot.set(qn('w:color'), '1A5276')
        bot.set(qn('w:space'), '4')
        pBdr.append(bot)
        pPr.append(pBdr)
    return p

def add_para(doc, text, bold=False, italic=False, color=None,
             align=None, size=11, indent=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(3)
    if align == 'center': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == 'justify': p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent: p.paragraph_format.left_indent = Cm(0.5)
    r = p.add_run(text)
    r.font.name = 'Arial'; r.font.size = Pt(size)
    r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = color
    return p

def add_bullet(doc, text, level=0, color=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after  = Pt(1)
    p.paragraph_format.left_indent  = Inches(0.3 * (level + 1))
    r = p.add_run(text)
    r.font.name = 'Arial'; r.font.size = Pt(10.5)
    if color: r.font.color.rgb = color
    return p

def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.left_indent  = Cm(0.5)
    r = p.add_run(text)
    r.font.name = 'Courier New'; r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)
    tc = p._p
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'F4F6F7')
    pPr.append(shd)
    return p

def add_table(doc, headers, rows, widths, header_color='1A5276'):
    n = len(headers) if headers else len(rows[0])
    t = doc.add_table(rows=0, cols=n)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    if headers:
        hr = t.add_row()
        for i, h in enumerate(headers):
            c = hr.cells[i]; c.width = Cm(widths[i]); c.text = ''
            p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rn = p.add_run(h)
            rn.font.name = 'Arial'; rn.font.size = Pt(10)
            rn.bold = True; rn.font.color.rgb = BLANC
            set_cell_bg(c, header_color)
    for ri, row in enumerate(rows):
        r = t.add_row()
        bg = 'FFFFFF' if ri % 2 == 0 else 'EBF5FB'
        for i, val in enumerate(row):
            c = r.cells[i]; c.width = Cm(widths[i]); c.text = ''
            p = c.paragraphs[0]
            rn = p.add_run(val)
            rn.font.name = 'Arial'; rn.font.size = Pt(10)
            set_cell_bg(c, bg)
    return t

def spacer(doc, n=1):
    for _ in range(n):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after  = Pt(0)

def page_break(doc):
    doc.add_page_break()

def set_margins(doc):
    s = doc.sections[0]
    s.top_margin = s.bottom_margin = Cm(2.2)
    s.left_margin = s.right_margin = Cm(2.5)

# ─────────────────────────────────────────────────────────────────────────────
doc = Document()
set_margins(doc)

# ══════════════════════ PAGE DE GARDE ═════════════════════════════════════════
spacer(doc, 5)
add_para(doc, "DOCUMENT D'ARCHITECTURE TECHNIQUE", bold=True, size=26,
         color=BLEU, align='center')
spacer(doc)
add_para(doc, "ArtisanTogo", bold=True, size=38, color=BLEU2, align='center')
add_para(doc, "Application Mobile de Mise en Relation Artisans & Clients",
         italic=True, size=14, color=GRIS, align='center')
spacer(doc, 2)
add_table(doc, [], [
    ["Version",          "1.0"],
    ["Date",             "Mai 2026"],
    ["Type",             "Architecture Technique - Mobile + Backend + Admin"],
    ["Stack principal",  "React Native · Node.js/NestJS · PostgreSQL · Socket.io"],
    ["Pays cible",       "Togo (Mobile Money : TMoney & Flooz)"],
    ["Auteur",           "Equipe Technique ArtisanTogo"],
], [5.5, 10])
spacer(doc, 4)
add_para(doc, "Document confidentiel - Usage interne", italic=True,
         color=GRIS, align='center', size=9)
page_break(doc)

# ══════════════════════ 1. VUE D'ENSEMBLE ═════════════════════════════════════
add_heading(doc, "1. VUE D'ENSEMBLE DE L'ARCHITECTURE", 1, BLEU)
add_para(doc, "ArtisanTogo repose sur une architecture trois-tiers classique, adaptee au contexte mobile africain : faible connectivite, paiements via Mobile Money, et base d'utilisateurs peu technophiles.", align='justify')
spacer(doc)

add_heading(doc, "1.1 Schema global", 2, BLEU2)
spacer(doc)
add_code(doc, "┌─────────────────────────────────────────────────────────────────┐")
add_code(doc, "│                        CLIENTS                                  │")
add_code(doc, "│  📱 App Mobile (iOS/Android)    🌐 Back-office Web (Admin)      │")
add_code(doc, "│       React Native (Expo)              React.js                 │")
add_code(doc, "└──────────────────┬──────────────────────────┬───────────────────┘")
add_code(doc, "                   │  HTTPS / WebSocket        │  HTTPS             ")
add_code(doc, "┌──────────────────▼──────────────────────────▼───────────────────┐")
add_code(doc, "│                     API GATEWAY / LOAD BALANCER                 │")
add_code(doc, "│                        (Nginx - DigitalOcean)                   │")
add_code(doc, "└──────────────────────────────┬──────────────────────────────────┘")
add_code(doc, "                               │                                    ")
add_code(doc, "┌──────────────────────────────▼──────────────────────────────────┐")
add_code(doc, "│                       BACKEND (NestJS)                          │")
add_code(doc, "│  REST API  │  WebSocket Server  │  Auth Service  │  Jobs Queue  │")
add_code(doc, "└──────┬─────┴──────────┬─────────┴───────┬────────┴──────┬───────┘")
add_code(doc, "       │                │                  │               │        ")
add_code(doc, "  ┌────▼────┐    ┌──────▼─────┐   ┌───────▼────┐  ┌──────▼──────┐ ")
add_code(doc, "  │  PgSQL  │    │   Redis     │   │  Firebase  │  │  S3 Storage │ ")
add_code(doc, "  │+PostGIS │    │  (Cache)    │   │   (Push)   │  │  (Photos)   │ ")
add_code(doc, "  └─────────┘    └────────────┘   └────────────┘  └─────────────┘ ")
add_code(doc, "                                                                    ")
add_code(doc, "  SERVICES EXTERNES                                                 ")
add_code(doc, "  ┌────────────┐  ┌────────────┐  ┌──────────────┐                ")
add_code(doc, "  │  TMoney    │  │   Flooz    │  │ Africa's     │                ")
add_code(doc, "  │  API       │  │   API      │  │ Talking (SMS)│                ")
add_code(doc, "  └────────────┘  └────────────┘  └──────────────┘                ")
spacer(doc)

add_heading(doc, "1.2 Principes architecturaux", 2, BLEU2)
add_bullet(doc, "API REST stateless : chaque requete est independante, facilite la scalabilite")
add_bullet(doc, "WebSocket pour le chat : connexion persistante uniquement pour la messagerie")
add_bullet(doc, "JWT pour l'authentification : tokens sans etat, expires apres 24h")
add_bullet(doc, "Mobile-first : UI concue pour petits ecrans, mode offline partiel")
add_bullet(doc, "Separation claire : mobile app / admin web / backend API")
page_break(doc)

# ══════════════════════ 2. FRONTEND MOBILE ════════════════════════════════════
add_heading(doc, "2. FRONTEND MOBILE (React Native / Expo)", 1, BLEU)

add_heading(doc, "2.1 Stack technique", 2, BLEU2)
spacer(doc)
add_table(doc,
    ["Package", "Version", "Role"],
    [
        ["expo",                    "SDK 56",   "Framework de base React Native"],
        ["react-native",            "0.85.x",   "Core mobile (iOS + Android)"],
        ["@react-navigation/native","v7",        "Systeme de navigation entre ecrans"],
        ["@react-navigation/native-stack","v7",  "Navigation en pile (stack)"],
        ["@react-navigation/bottom-tabs","v7",   "Barre de navigation bas d'ecran"],
        ["axios",                   "1.x",       "Requetes HTTP vers l'API"],
        ["socket.io-client",        "4.x",       "Chat temps reel"],
        ["zustand",                 "4.x",       "Gestion d'etat global (leger)"],
        ["react-native-maps",       "1.x",       "Carte OpenStreetMap/Google Maps"],
        ["expo-location",           "17.x",      "GPS et geolocalisation"],
        ["expo-image-picker",       "16.x",      "Selection de photos depuis la galerie"],
        ["expo-notifications",      "0.29.x",    "Notifications push (FCM)"],
        ["react-native-async-storage","2.x",     "Stockage local (token, prefs)"],
        ["expo-secure-store",       "14.x",      "Stockage securise du JWT"],
    ],
    [5, 2.5, 8.5]
)
spacer(doc)

add_heading(doc, "2.2 Structure des dossiers", 2, BLEU2)
spacer(doc)
add_code(doc, "ArtisanTogo/")
add_code(doc, "├── src/")
add_code(doc, "│   ├── screens/")
add_code(doc, "│   │   ├── auth/          # SplashScreen, Onboarding, Login, OTP, ChooseAccount")
add_code(doc, "│   │   ├── client/        # Accueil, Recherche, Carte, ProfilArtisan, ...")
add_code(doc, "│   │   ├── artisan/       # Dashboard, Profil, Disponibilites, Revenus, ...")
add_code(doc, "│   │   └── shared/        # Chat, RDV, Paiement, Notifications, ...")
add_code(doc, "│   ├── components/")
add_code(doc, "│   │   ├── common/        # Button, Input, Card, Badge, Avatar, ...")
add_code(doc, "│   │   ├── client/        # ArtisanCard, SearchBar, CategoryGrid, ...")
add_code(doc, "│   │   └── artisan/       # DemandCard, RevenueChart, CalendarView, ...")
add_code(doc, "│   ├── navigation/")
add_code(doc, "│   │   ├── index.js       # AppNavigator principal")
add_code(doc, "│   │   ├── AuthStack.js   # Stack d'authentification")
add_code(doc, "│   │   ├── ClientTabs.js  # Tabs client (Accueil/Recherche/RDV/Profil)")
add_code(doc, "│   │   └── ArtisanTabs.js # Tabs artisan (Dashboard/Demandes/Dispos/Profil)")
add_code(doc, "│   ├── services/")
add_code(doc, "│   │   ├── api.js         # Instance Axios + intercepteurs")
add_code(doc, "│   │   ├── auth.service.js")
add_code(doc, "│   │   ├── artisan.service.js")
add_code(doc, "│   │   ├── chat.service.js")
add_code(doc, "│   │   └── payment.service.js")
add_code(doc, "│   ├── store/")
add_code(doc, "│   │   ├── useAuthStore.js    # Token, user, type de compte")
add_code(doc, "│   │   ├── useChatStore.js    # Conversations, messages")
add_code(doc, "│   │   └── useLocationStore.js # Position GPS")
add_code(doc, "│   ├── constants/")
add_code(doc, "│   │   ├── colors.js")
add_code(doc, "│   │   ├── fonts.js")
add_code(doc, "│   │   └── config.js      # BASE_URL API, timeouts, ...")
add_code(doc, "│   └── utils/")
add_code(doc, "│       ├── formatters.js  # Formatage FCFA, dates, distances")
add_code(doc, "│       └── validators.js  # Validation numero togo, formulaires")
add_code(doc, "├── assets/")
add_code(doc, "│   ├── images/            # Logo, illustrations")
add_code(doc, "│   └── fonts/")
add_code(doc, "├── App.js")
add_code(doc, "└── app.json              # Config Expo (nom, icone, splash, permissions)")
spacer(doc)

add_heading(doc, "2.3 Architecture de Navigation", 2, BLEU2)
spacer(doc)
add_code(doc, "AppNavigator")
add_code(doc, "├── AuthStack  (si non connecte)")
add_code(doc, "│   ├── SplashScreen")
add_code(doc, "│   ├── OnboardingScreen")
add_code(doc, "│   ├── LoginScreen       ← saisie numero +228")
add_code(doc, "│   ├── OTPScreen         ← verification code SMS (6 chiffres)")
add_code(doc, "│   └── ChooseAccountScreen ← Client ou Artisan")
add_code(doc, "│")
add_code(doc, "├── ClientTabs  (si connecte en tant que Client)")
add_code(doc, "│   ├── AccueilStack")
add_code(doc, "│   │   ├── AccueilScreen")
add_code(doc, "│   │   ├── ResultatsRechercheScreen")
add_code(doc, "│   │   ├── CarteScreen")
add_code(doc, "│   │   ├── ProfilArtisanScreen")
add_code(doc, "│   │   └── GaleriePhotosScreen")
add_code(doc, "│   ├── MessagesStack")
add_code(doc, "│   │   ├── ListeConversationsScreen")
add_code(doc, "│   │   └── ChatScreen")
add_code(doc, "│   ├── RDVStack")
add_code(doc, "│   │   ├── MesRDVScreen")
add_code(doc, "│   │   ├── PriseRDVScreen")
add_code(doc, "│   │   ├── ConfirmationRDVScreen")
add_code(doc, "│   │   ├── DetailRDVScreen")
add_code(doc, "│   │   ├── PaiementScreen")
add_code(doc, "│   │   ├── ConfirmationPaiementScreen")
add_code(doc, "│   │   └── EvaluationScreen")
add_code(doc, "│   └── ProfilClientScreen")
add_code(doc, "│")
add_code(doc, "└── ArtisanTabs  (si connecte en tant qu'Artisan)")
add_code(doc, "    ├── DashboardScreen")
add_code(doc, "    ├── DemandesStack")
add_code(doc, "    │   ├── MesDemandesScreen")
add_code(doc, "    │   └── DetailDemandeScreen")
add_code(doc, "    ├── DisponibilitesScreen")
add_code(doc, "    └── ProfilStack")
add_code(doc, "        ├── MonProfilScreen")
add_code(doc, "        ├── EditionProfilScreen")
add_code(doc, "        ├── MesRevenusScreen")
add_code(doc, "        └── HistoriquePrestationsScreen")
spacer(doc)

add_heading(doc, "2.4 Gestion de l'etat (Zustand)", 2, BLEU2)
spacer(doc)
add_code(doc, "// useAuthStore.js")
add_code(doc, "{ user, token, accountType, isLoggedIn,")
add_code(doc, "  login(), logout(), setUser() }")
add_code(doc, "")
add_code(doc, "// useChatStore.js")
add_code(doc, "{ conversations[], messages{}, unreadCount,")
add_code(doc, "  addMessage(), markAsRead(), setConversations() }")
add_code(doc, "")
add_code(doc, "// useLocationStore.js")
add_code(doc, "{ latitude, longitude, city,")
add_code(doc, "  setLocation(), requestPermission() }")
page_break(doc)

# ══════════════════════ 3. BACKEND ════════════════════════════════════════════
add_heading(doc, "3. BACKEND (Node.js / NestJS)", 1, BLEU)

add_heading(doc, "3.1 Stack technique", 2, BLEU2)
spacer(doc)
add_table(doc,
    ["Package", "Version", "Role"],
    [
        ["@nestjs/core",          "10.x", "Framework backend principal"],
        ["@nestjs/common",        "10.x", "Decorateurs, modules, pipes, guards"],
        ["@nestjs/jwt",           "10.x", "Generation et validation des JWT"],
        ["@nestjs/websockets",    "10.x", "Serveur WebSocket (chat temps reel)"],
        ["@nestjs/swagger",       "7.x",  "Documentation API auto-generee"],
        ["typeorm",               "0.3.x","ORM pour PostgreSQL"],
        ["pg",                    "8.x",  "Driver PostgreSQL natif"],
        ["socket.io",             "4.x",  "Chat temps reel"],
        ["bcrypt",                "5.x",  "Hachage des donnees sensibles"],
        ["class-validator",       "0.14.x","Validation des DTOs"],
        ["multer",                "1.x",  "Upload de fichiers (photos)"],
        ["@aws-sdk/client-s3",    "3.x",  "Upload vers DigitalOcean Spaces/S3"],
        ["bull",                  "4.x",  "File de taches (jobs SMS, notifications)"],
        ["redis",                 "4.x",  "Cache et session socket"],
    ],
    [5, 2, 8.5]
)
spacer(doc)

add_heading(doc, "3.2 Structure des modules NestJS", 2, BLEU2)
spacer(doc)
add_code(doc, "backend/")
add_code(doc, "├── src/")
add_code(doc, "│   ├── auth/          # Inscription, connexion, OTP, JWT")
add_code(doc, "│   ├── users/         # Profils utilisateurs (artisan + client)")
add_code(doc, "│   ├── artisans/      # Profil artisan, metiers, geolocalisation")
add_code(doc, "│   ├── search/        # Recherche geographique (PostGIS)")
add_code(doc, "│   ├── chat/          # Messagerie WebSocket + historique")
add_code(doc, "│   ├── appointments/  # Rendez-vous (CRUD + statuts)")
add_code(doc, "│   ├── payments/      # Integration TMoney & Flooz")
add_code(doc, "│   ├── reviews/       # Notes et avis")
add_code(doc, "│   ├── notifications/ # Push FCM + emails")
add_code(doc, "│   ├── uploads/       # Photos (S3/Spaces)")
add_code(doc, "│   ├── admin/         # Routes back-office")
add_code(doc, "│   └── common/        # Guards, interceptors, pipes, filters")
add_code(doc, "├── .env")
add_code(doc, "└── docker-compose.yml")
spacer(doc)

add_heading(doc, "3.3 Endpoints API principaux", 2, BLEU2)
spacer(doc)
add_heading(doc, "Authentification", 3, RGBColor(0x2C, 0x3E, 0x50))
add_table(doc,
    ["Methode", "Endpoint", "Description", "Auth"],
    [
        ["POST", "/auth/send-otp",     "Envoyer un code OTP par SMS",          "Non"],
        ["POST", "/auth/verify-otp",   "Verifier le code OTP → retourne JWT",  "Non"],
        ["POST", "/auth/register",     "Finaliser la creation du compte",       "JWT"],
        ["POST", "/auth/refresh",      "Rafraichir le token JWT",               "JWT"],
        ["POST", "/auth/logout",       "Invalider le token",                    "JWT"],
    ],
    [2, 4.5, 6.5, 2.5]
)
spacer(doc)
add_heading(doc, "Artisans & Recherche", 3, RGBColor(0x2C, 0x3E, 0x50))
add_table(doc,
    ["Methode", "Endpoint", "Description", "Auth"],
    [
        ["GET",   "/artisans/nearby",         "Artisans proches (lat, lng, rayon, metier)", "JWT"],
        ["GET",   "/artisans/:id",            "Profil complet d'un artisan",                "JWT"],
        ["PUT",   "/artisans/profile",        "Modifier son profil artisan",                "JWT"],
        ["POST",  "/artisans/availability",   "Definir ses disponibilites",                 "JWT"],
        ["GET",   "/artisans/:id/reviews",    "Avis d'un artisan",                          "JWT"],
        ["GET",   "/metiers",                 "Liste des metiers disponibles",              "Non"],
    ],
    [2, 5, 6, 2.5]
)
spacer(doc)
add_heading(doc, "Chat & Messagerie", 3, RGBColor(0x2C, 0x3E, 0x50))
add_table(doc,
    ["Methode", "Endpoint", "Description", "Auth"],
    [
        ["GET",  "/conversations",          "Liste des conversations",            "JWT"],
        ["POST", "/conversations",          "Demarrer une conversation",          "JWT"],
        ["GET",  "/conversations/:id/messages","Historique des messages",         "JWT"],
        ["POST", "/uploads/image",          "Uploader une image (chat/profil)",   "JWT"],
    ],
    [2, 5, 6, 2.5]
)
spacer(doc)
add_heading(doc, "Rendez-vous & Paiements", 3, RGBColor(0x2C, 0x3E, 0x50))
add_table(doc,
    ["Methode", "Endpoint", "Description", "Auth"],
    [
        ["POST",  "/appointments",              "Creer une demande de RDV",        "JWT"],
        ["GET",   "/appointments",              "Mes rendez-vous",                 "JWT"],
        ["PATCH", "/appointments/:id/confirm",  "Confirmer un RDV (artisan)",      "JWT"],
        ["PATCH", "/appointments/:id/cancel",   "Annuler un RDV",                  "JWT"],
        ["PATCH", "/appointments/:id/complete", "Marquer comme termine (artisan)", "JWT"],
        ["POST",  "/payments/initiate",         "Initier un paiement TMoney/Flooz","JWT"],
        ["POST",  "/payments/callback",         "Webhook paiement (operateur)",    "Secret"],
        ["GET",   "/payments/history",          "Historique des transactions",     "JWT"],
    ],
    [2, 5.5, 5.5, 2.5]
)
page_break(doc)

# ══════════════════════ 4. BASE DE DONNEES ════════════════════════════════════
add_heading(doc, "4. BASE DE DONNEES (PostgreSQL + PostGIS)", 1, BLEU)

add_heading(doc, "4.1 Schema des tables", 2, BLEU2)
spacer(doc)
add_code(doc, "-- Table Users")
add_code(doc, "users { id, phone, name, account_type, is_verified, fcm_token,")
add_code(doc, "        created_at, updated_at, is_active }")
add_code(doc, "")
add_code(doc, "-- Table Artisan Profiles")
add_code(doc, "artisan_profiles { id, user_id, metier[], description, zone,")
add_code(doc, "                   location GEOMETRY(Point,4326),  ← PostGIS")
add_code(doc, "                   rayon_km, tarifs_json, note_moyenne,")
add_code(doc, "                   nb_avis, nb_prestations, is_verified_badge,")
add_code(doc, "                   disponibilite_json, response_rate }")
add_code(doc, "")
add_code(doc, "-- Table Photos")
add_code(doc, "photos { id, artisan_id, url, type (profil/realisation), created_at }")
add_code(doc, "")
add_code(doc, "-- Table Conversations")
add_code(doc, "conversations { id, artisan_id, client_id, last_message,")
add_code(doc, "                last_message_at, created_at }")
add_code(doc, "")
add_code(doc, "-- Table Messages")
add_code(doc, "messages { id, conv_id, sender_id, content, type (text/image),")
add_code(doc, "           media_url, is_read, read_at, created_at }")
add_code(doc, "")
add_code(doc, "-- Table Appointments")
add_code(doc, "appointments { id, artisan_id, client_id, date_time,")
add_code(doc, "               status (pending/confirmed/in_progress/done/cancelled),")
add_code(doc, "               description, address, cancel_reason, created_at }")
add_code(doc, "")
add_code(doc, "-- Table Transactions")
add_code(doc, "transactions { id, appointment_id, amount, commission, net_amount,")
add_code(doc, "               method (tmoney/flooz/cash), status (pending/success/failed),")
add_code(doc, "               external_ref, initiated_at, completed_at }")
add_code(doc, "")
add_code(doc, "-- Table Reviews")
add_code(doc, "reviews { id, appointment_id, reviewer_id, artisan_id,")
add_code(doc, "          note_qualite, note_ponctualite, note_communication,")
add_code(doc, "          note_moyenne, commentaire, photo_url,")
add_code(doc, "          artisan_reply, created_at }")
add_code(doc, "")
add_code(doc, "-- Table Notifications")
add_code(doc, "notifications { id, user_id, type, title, body,")
add_code(doc, "                data_json, is_read, created_at }")
spacer(doc)

add_heading(doc, "4.2 Requete de recherche geographique (PostGIS)", 2, BLEU2)
spacer(doc)
add_code(doc, "-- Trouver les artisans dans un rayon de 5km autour d'un client")
add_code(doc, "SELECT ap.*, u.name, u.phone,")
add_code(doc, "  ST_Distance(")
add_code(doc, "    ap.location::geography,")
add_code(doc, "    ST_MakePoint(:lng, :lat)::geography")
add_code(doc, "  ) AS distance_metres")
add_code(doc, "FROM artisan_profiles ap")
add_code(doc, "JOIN users u ON u.id = ap.user_id")
add_code(doc, "WHERE")
add_code(doc, "  u.is_active = true")
add_code(doc, "  AND :metier = ANY(ap.metier)")
add_code(doc, "  AND ST_DWithin(")
add_code(doc, "    ap.location::geography,")
add_code(doc, "    ST_MakePoint(:lng, :lat)::geography,")
add_code(doc, "    :rayon_metres")
add_code(doc, "  )")
add_code(doc, "ORDER BY distance_metres ASC, ap.note_moyenne DESC;")
page_break(doc)

# ══════════════════════ 5. CHAT TEMPS REEL ════════════════════════════════════
add_heading(doc, "5. CHAT TEMPS REEL (Socket.io)", 1, BLEU)

add_heading(doc, "5.1 Architecture WebSocket", 2, BLEU2)
spacer(doc)
add_code(doc, "Client Mobile                    Serveur NestJS")
add_code(doc, "     │                                  │")
add_code(doc, "     │── connect({ token: JWT }) ──────►│ Authentification")
add_code(doc, "     │◄─ connected ──────────────────── │")
add_code(doc, "     │                                  │")
add_code(doc, "     │── join_conversation({ convId })─►│ Rejoindre la room")
add_code(doc, "     │                                  │")
add_code(doc, "     │── send_message({ convId, text})─►│ Enregistrer en BD")
add_code(doc, "     │                                  │── broadcast to room")
add_code(doc, "     │◄─ new_message({ ... }) ──────────│ (artisan + client)")
add_code(doc, "     │                                  │")
add_code(doc, "     │── mark_read({ convId }) ─────────►│ Marquer comme lu")
add_code(doc, "     │◄─ messages_read ─────────────────│")
spacer(doc)

add_heading(doc, "5.2 Evenements Socket", 2, BLEU2)
spacer(doc)
add_table(doc,
    ["Evenement", "Direction", "Description"],
    [
        ["connect",             "Client → Serveur", "Connexion avec JWT"],
        ["join_conversation",   "Client → Serveur", "Rejoindre une room de conversation"],
        ["send_message",        "Client → Serveur", "Envoyer un message texte ou image"],
        ["new_message",         "Serveur → Client", "Nouveau message recu"],
        ["mark_read",           "Client → Serveur", "Marquer messages comme lus"],
        ["messages_read",       "Serveur → Client", "Confirmation de lecture"],
        ["typing_start",        "Client → Serveur", "Indicateur 'en train d'ecrire'"],
        ["typing_stop",         "Client → Serveur", "Arret de la saisie"],
        ["user_typing",         "Serveur → Client", "Notifier l'autre utilisateur"],
        ["artisan_status",      "Serveur → Client", "Statut artisan (en ligne/hors ligne)"],
    ],
    [4.5, 4, 7]
)
page_break(doc)

# ══════════════════════ 6. PAIEMENTS MOBILE MONEY ════════════════════════════
add_heading(doc, "6. INTEGRATION PAIEMENTS MOBILE MONEY", 1, BLEU)

add_heading(doc, "6.1 Flux de paiement TMoney / Flooz", 2, BLEU2)
spacer(doc)
add_code(doc, "Client App          Backend ArtisanTogo        API Operateur")
add_code(doc, "    │                       │                       │")
add_code(doc, "    │─ POST /payments/initiate ──────────────────►  │")
add_code(doc, "    │  { appointmentId,      │                       │")
add_code(doc, "    │    method: 'tmoney',   │─ Appel API TMoney ───►│")
add_code(doc, "    │    phone: '+22890...' }│  (montant, ref, phone)│")
add_code(doc, "    │                        │◄─ { transactionId } ──│")
add_code(doc, "    │◄─ { status: 'pending', │                       │")
add_code(doc, "    │    transactionId } ────│                       │")
add_code(doc, "    │                        │                       │")
add_code(doc, "    │  [Client confirme      │                       │")
add_code(doc, "    │   sur son telephone]   │◄─ Webhook callback ───│")
add_code(doc, "    │                        │  { status: 'success' }│")
add_code(doc, "    │                        │─ Update transaction ──►BD")
add_code(doc, "    │                        │─ Notifier artisan ────►FCM")
add_code(doc, "    │◄─ Push notification ───│  'Paiement recu !'    │")
add_code(doc, "    │   'Paiement envoye !'  │                       │")
spacer(doc)

add_heading(doc, "6.2 Commission et reversement", 2, BLEU2)
spacer(doc)
add_table(doc,
    ["Etape", "Description", "Exemple (20 000 FCFA)"],
    [
        ["1. Paiement client",    "Le client paie le montant convenu",       "20 000 FCFA"],
        ["2. Reception backend",  "Le backend recoit la confirmation",        "20 000 FCFA"],
        ["3. Commission deduite", "5% preleve par la plateforme",             "- 1 000 FCFA"],
        ["4. Reversement artisan","Virement vers le compte Mobile Money",     "19 000 FCFA"],
        ["5. Recu genere",        "PDF envoye au client et a l'artisan",      "Reference #TRX-xxx"],
    ],
    [4, 8, 4.5]
)
page_break(doc)

# ══════════════════════ 7. SERVICES EXTERNES ══════════════════════════════════
add_heading(doc, "7. SERVICES EXTERNES ET INTÉGRATIONS", 1, BLEU)
spacer(doc)
add_table(doc,
    ["Service", "Usage", "Fournisseur", "Cout estime"],
    [
        ["OTP SMS",         "Envoi codes de verification",      "Africa's Talking",     "~15 FCFA/SMS"],
        ["Push Notifications","Alertes RDV, messages, paiements","Firebase FCM (Google)","Gratuit"],
        ["Stockage photos",  "Photos profil et realisations",    "DigitalOcean Spaces",  "~3000 FCFA/mois"],
        ["Paiement TMoney",  "Transactions Mobile Money Togocel","API Togocel",          "Negociable"],
        ["Paiement Flooz",   "Transactions Mobile Money Moov",   "API Moov Togo",        "Negociable"],
        ["Cartes / Geo",     "Localisation artisans sur carte",  "OpenStreetMap + Mapbox","Gratuit (OSM)"],
        ["Monitoring",       "Surveillance erreurs production",  "Sentry",               "Gratuit (base)"],
        ["Emails transac.",  "Recus, alertes admin",             "SendGrid / Brevo",     "Gratuit (base)"],
    ],
    [3.5, 4.5, 4, 3.5]
)
page_break(doc)

# ══════════════════════ 8. INFRASTRUCTURE ════════════════════════════════════
add_heading(doc, "8. INFRASTRUCTURE ET DEPLOIEMENT", 1, BLEU)

add_heading(doc, "8.1 Architecture serveurs (DigitalOcean)", 2, BLEU2)
spacer(doc)
add_table(doc,
    ["Composant", "Serveur", "Spec recommandee", "Cout/mois"],
    [
        ["Backend NestJS",    "Droplet Ubuntu",     "2 vCPU / 4 Go RAM",   "~14 000 FCFA"],
        ["Base de donnees",   "Managed PostgreSQL", "1 vCPU / 1 Go RAM",   "~9 000 FCFA"],
        ["Redis (cache/jobs)","Managed Redis",      "1 Go RAM",            "~9 000 FCFA"],
        ["Stockage fichiers", "Spaces (S3-like)",   "250 Go",              "~3 000 FCFA"],
        ["Reverse proxy",     "Nginx sur Droplet",  "Inclus avec backend", "Inclus"],
        ["SSL/HTTPS",         "Let's Encrypt",      "Certif auto-renew",   "Gratuit"],
    ],
    [3.5, 4, 5, 3]
)
spacer(doc)

add_heading(doc, "8.2 Pipeline CI/CD (GitHub Actions)", 2, BLEU2)
spacer(doc)
add_code(doc, "Push sur branche 'main'")
add_code(doc, "        │")
add_code(doc, "        ▼")
add_code(doc, "┌─────────────────┐")
add_code(doc, "│  GitHub Actions │")
add_code(doc, "│  1. npm install │")
add_code(doc, "│  2. Tests auto  │")
add_code(doc, "│  3. Build       │")
add_code(doc, "│  4. SSH deploy  │")
add_code(doc, "└────────┬────────┘")
add_code(doc, "         │ SSH + rsync")
add_code(doc, "         ▼")
add_code(doc, "┌─────────────────┐")
add_code(doc, "│ Serveur Digital │")
add_code(doc, "│ Ocean (Droplet) │")
add_code(doc, "│  pm2 restart    │")
add_code(doc, "└─────────────────┘")
spacer(doc)

add_heading(doc, "8.3 Variables d'environnement (.env)", 2, BLEU2)
spacer(doc)
add_code(doc, "# Base de donnees")
add_code(doc, "DATABASE_URL=postgresql://user:pass@host:5432/artisantogo")
add_code(doc, "REDIS_URL=redis://host:6379")
add_code(doc, "")
add_code(doc, "# Authentification")
add_code(doc, "JWT_SECRET=<cle_secrete_longue>")
add_code(doc, "JWT_EXPIRES_IN=24h")
add_code(doc, "OTP_EXPIRES_IN=600  # 10 minutes en secondes")
add_code(doc, "")
add_code(doc, "# SMS (Africa's Talking)")
add_code(doc, "AT_API_KEY=<votre_cle>")
add_code(doc, "AT_USERNAME=<votre_username>")
add_code(doc, "AT_SENDER_ID=ArtisanTG")
add_code(doc, "")
add_code(doc, "# Firebase (Push notifications)")
add_code(doc, "FIREBASE_PROJECT_ID=artisantogo")
add_code(doc, "FIREBASE_PRIVATE_KEY=<cle_privee>")
add_code(doc, "")
add_code(doc, "# Paiements")
add_code(doc, "TMONEY_API_URL=https://api.togocel.tg/payments")
add_code(doc, "TMONEY_API_KEY=<votre_cle>")
add_code(doc, "FLOOZ_API_URL=https://api.moov.tg/flooz")
add_code(doc, "FLOOZ_API_KEY=<votre_cle>")
add_code(doc, "COMMISSION_RATE=0.05  # 5%")
add_code(doc, "")
add_code(doc, "# Stockage")
add_code(doc, "DO_SPACES_KEY=<votre_cle>")
add_code(doc, "DO_SPACES_SECRET=<votre_secret>")
add_code(doc, "DO_SPACES_BUCKET=artisantogo-media")
add_code(doc, "DO_SPACES_ENDPOINT=fra1.digitaloceanspaces.com")
page_break(doc)

# ══════════════════════ 9. SECURITE ═══════════════════════════════════════════
add_heading(doc, "9. SECURITE", 1, BLEU)
spacer(doc)
add_table(doc,
    ["Menace", "Mesure de protection", "Implementation"],
    [
        ["Acces non autorise",       "JWT + expiration 24h",                  "Guard NestJS sur chaque route protegee"],
        ["Brute force OTP",          "Rate limiting : 5 tentatives/10min",    "ThrottlerModule + Redis counter"],
        ["Injection SQL",            "ORM TypeORM + requetes parametrees",    "Jamais de requetes SQL brutes"],
        ["Upload malveillant",       "Validation type MIME + taille max 5Mo", "Multer + sharp pour validation"],
        ["Vol de token",             "SecureStore Expo (chiffre natif iOS/Android)","expo-secure-store uniquement"],
        ["HTTPS obligatoire",        "TLS 1.3 via Nginx + Let's Encrypt",     "Redirect HTTP → HTTPS"],
        ["Donnees sensibles",        "Variables d'env, jamais dans le code",  ".env + secrets GitHub Actions"],
        ["Acces admin non autorise", "Role ADMIN verifie cote serveur",       "RolesGuard NestJS"],
    ],
    [4, 5, 6.5]
)
page_break(doc)

# ══════════════════════ 10. BACK-OFFICE ADMIN WEB ════════════════════════════
add_heading(doc, "10. BACK-OFFICE ADMIN (React.js)", 1, BLEU)

add_heading(doc, "10.1 Stack technique", 2, BLEU2)
spacer(doc)
add_table(doc,
    ["Package", "Role"],
    [
        ["React.js 18",           "Framework UI"],
        ["Ant Design (antd)",     "Composants UI pro : tables, formulaires, graphiques"],
        ["React Router v6",       "Navigation entre les pages admin"],
        ["Axios",                 "Appels API vers le backend"],
        ["Chart.js / Recharts",   "Graphiques de statistiques et revenus"],
        ["TanStack Table",        "Tableaux avances avec tri, filtre, pagination"],
    ],
    [5, 11]
)
spacer(doc)

add_heading(doc, "10.2 Pages du back-office", 2, BLEU2)
add_bullet(doc, "/login                → Connexion administrateur (email + mot de passe)")
add_bullet(doc, "/dashboard            → Stats globales, activite recente, transactions")
add_bullet(doc, "/artisans             → Liste + recherche + filtres par metier/ville/statut")
add_bullet(doc, "/artisans/:id         → Detail artisan, validation badge Verifie")
add_bullet(doc, "/clients              → Liste des clients inscrits")
add_bullet(doc, "/clients/:id          → Detail client, historique prestations")
add_bullet(doc, "/moderation           → Signalements et avis a moderer")
add_bullet(doc, "/transactions         → Toutes les transactions + statuts")
add_bullet(doc, "/finance              → Revenus, commissions, graphiques mensuels")
add_bullet(doc, "/notifications        → Envoi de push notifications groupees")
add_bullet(doc, "/settings             → Configuration plateforme (taux commission, ...)")
page_break(doc)

# ══════════════════════ 11. CONVENTIONS DE CODE ═══════════════════════════════
add_heading(doc, "11. CONVENTIONS DE CODE ET BONNES PRATIQUES", 1, BLEU)

add_heading(doc, "11.1 Nommage", 2, BLEU2)
add_bullet(doc, "Composants React Native : PascalCase  →  ArtisanCard.js, ChatBubble.js")
add_bullet(doc, "Fonctions et variables  : camelCase   →  fetchNearbyArtisans(), userToken")
add_bullet(doc, "Constantes              : UPPER_SNAKE →  BASE_URL, COMMISSION_RATE")
add_bullet(doc, "Fichiers services       : kebab-case  →  auth.service.js, payment.service.js")
add_bullet(doc, "Tables base de donnees  : snake_case  →  artisan_profiles, created_at")

add_heading(doc, "11.2 Git Workflow", 2, BLEU2)
spacer(doc)
add_code(doc, "main          ← Production uniquement (deploy auto)")
add_code(doc, "develop       ← Integration de toutes les features")
add_code(doc, "feature/xxx   ← Nouvelle fonctionnalite (ex: feature/chat)")
add_code(doc, "fix/xxx       ← Correction de bug (ex: fix/otp-expiry)")
add_code(doc, "release/x.x   ← Preparation d'une version")
spacer(doc)
add_para(doc, "Format des commits : type(scope): description")
add_code(doc, "feat(auth): ajouter la verification OTP par SMS")
add_code(doc, "fix(chat): corriger la reconnexion WebSocket")
add_code(doc, "style(ui): ajuster les couleurs du bouton paiement")
add_code(doc, "docs(api): documenter les endpoints de paiement")

add_heading(doc, "11.3 Standards API REST", 2, BLEU2)
add_bullet(doc, "Reponses success  : { data: {...}, message: 'OK' }  → HTTP 200/201")
add_bullet(doc, "Reponses erreur   : { error: 'code', message: '...' } → HTTP 4xx/5xx")
add_bullet(doc, "Pagination        : { data: [], total, page, limit }")
add_bullet(doc, "Dates             : Format ISO 8601  →  2026-05-23T01:30:00Z")
add_bullet(doc, "Montants          : Toujours en FCFA (entier), jamais de float")
spacer(doc, 2)

add_para(doc, "--- Fin du Document d'Architecture Technique - ArtisanTogo v1.0 - Mai 2026 ---",
         italic=True, color=GRIS, align='center', size=9)

# ─── Save ──────────────────────────────────────────────────────────────────────
doc.save(r"D:\coursprojets\ArtisanTogo\ArtisanTogo_Architecture_Technique_v1.0.docx")
print("OK: Document genere avec succes!")
