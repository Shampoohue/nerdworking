import sqlite3
import datetime
from werkzeug.utils import secure_filename
import os, uuid

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def __get_db():
    conn = sqlite3.connect("nerdworking.db")
    conn.row_factory = sqlite3.Row
    return conn

def monthconversion(mes):
    m = ""
    match mes:
        case 1:
            m = "ene"
        case 2:
            m = "feb"
        case 3:
            m = "mar"
        case 4:
            m = "abr"
        case 5:
            m = "may"
        case 6:
            m = "jun"
        case 7:
            m = "jul"
        case 8:
            m = "ago"
        case 9:
            m = "sep"
        case 10:
            m = "oct"
        case 11:
            m = "nov"
        case 12:
            m = "dic"
        case _:
            m = "???"
    return m

def maketimestr(dttiempo):
    timecom = datetime.datetime.now() - dttiempo
    tiempo = "Hace "
    if timecom.days > 15:
        tiempo = str(dttiempo.day) + "/" + monthconversion(dttiempo.month) + "/" + str(dttiempo.year)
    elif timecom.days > 1:
        tiempo += str(timecom.days) + " dias" 
    elif timecom.days == 1:
        tiempo += str(timecom.days) + " dia"
    elif timecom.seconds >= 7200:
        tiempo += str(int(timecom.seconds / 3600)) + " horas"
    elif timecom.seconds >= 3600:
        tiempo += str(int(timecom.seconds / 3600)) + " hora"
    elif timecom.seconds >= 120:
        tiempo += str(int(timecom.seconds / 60)) + " minutos"
    elif timecom.seconds >= 60:
        tiempo += str(int(timecom.seconds / 60)) + " minutos"
    elif timecom.seconds == 1:
        tiempo += str(timecom.seconds) + " segundo"
    else:
        tiempo += str(timecom.seconds) + " segundos"
    return tiempo

def get_everyman(instruct, categories, cutbody, hastime, hastags, likeid=0):
    conn = __get_db() 
    cursor = conn.cursor()
    cursor.execute(instruct)
    datos = cursor.fetchall()
    if not datos:
        return []

    posts = []
    for fila in datos:
        everyman = {}
        i = 0
        for category in categories:
            everyman[category] = fila[i]
            if category == "body" and cutbody:
                everyman[category] = fila[i][0:170] + "..."
            i+=1

        if hastags:
            tagcursor = conn.cursor()
            taginstruct = "SELECT term FROM tags WHERE tsuku = ?;"
            tagcursor.execute(taginstruct, (fila[0],))
            tagdatos = tagcursor.fetchall()
            tags = []
            if tagdatos:
                for tag in tagdatos:
                    tags.append(tag[0])
            everyman["tags"] = tags
            tagcursor.close()

        if hastime:
            timecursor = conn.cursor()
            timeinstruct = "SELECT año, mes, dia, hora, min, seg FROM tiempo WHERE everyman = ?;"
            timecursor.execute(timeinstruct, (fila[0],))
            timedatos = timecursor.fetchone()
            dttiempo = datetime.datetime(timedatos[0], timedatos[1], timedatos[2], timedatos[3], timedatos[4], timedatos[5])
            everyman["tiempo"] = maketimestr(dttiempo)
            timecursor.close()

        if likeid > 0:
            likecursor = conn.cursor()
            likeinstruct = "SELECT interesado FROM interes WHERE user=? AND post=?;"
            likecursor.execute(likeinstruct, (likeid, fila[0],))
            likedatos = likecursor.fetchone()
            if likedatos is None:
                everyman["interes"] = 0
            else:
                everyman["interes"] = likedatos[0]
            likecursor.close()
        
        posts.append(everyman)
    cursor.close()
    conn.close()
    return posts

def get_friendly(users, myuser):
    conn = __get_db()
    cursor = conn.cursor()
    newusers = []
    for user in users:
        cursor.execute("SELECT * FROM amistad WHERE (friend1 = ? AND friend2 = ?) OR (friend1 = ? AND friend2 = ?)", (user["creador"], myuser, myuser, user["creador"],))
        data = cursor.fetchone()
        if data:
            if data[0] == myuser:
                user["iaccept"] = data[2]
                user["youaccept"] = data[3]
                user["checkmessages"] = data[4] == 0
            elif data[1] == myuser:
                user["iaccept"] = data[3]
                user["youaccept"] = data[2]
                user["checkmessages"] = data[5] == 0
            else:
                user["iaccept"] = 0
                user["youaccept"] = 0
                user["checkmessages"] = False
        else:
            user["iaccept"] = 0
            user["youaccept"] = 0
            user["checkmessages"] = False
        newusers.append(user)
    return newusers

def get_posts(userid, admin):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile, p.aceptable
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN tiempo t ON t.everyman = p.id
        JOIN everyman img ON img.creator = p.creator
        WHERE (p.aceptable = 1 OR 1 = """+ str(admin) +""" OR p.creator = """ + str(userid) +""") AND p.tipo = 'Post' AND img.tipo = 'Perfil'
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile", "aceptable"], True, True, True, userid)

def get_posts_search(search, userid, admin):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile, p.aceptable
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN tiempo t ON t.everyman = p.id
        JOIN everyman img ON img.creator = p.creator
        WHERE (p.aceptable = 1 OR 1 = """+ str(admin) +""" OR p.creator = """ + str(userid) +""") AND p.tipo = 'Post' AND img.tipo = 'Perfil' AND (p.titulo LIKE '%""" + search + """%' OR p.body LIKE '%""" + search + """%')
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile", "aceptable"], True, True, True, userid)

def get_posts_search_tags(search, userid, admin):
    return search_tags(get_posts(userid, admin), search)

def get_posts_search_not_accepted(userid, admin):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile, p.aceptable
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN tiempo t ON t.everyman = p.id
        JOIN everyman img ON img.creator = p.creator
        WHERE (p.aceptable = 1 OR 1 = """+ str(admin) +""" OR p.creator = """ + str(userid) +""") AND p.tipo = 'Post' AND img.tipo = 'Perfil' AND p.aceptable = 0
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile", "aceptable"], True, True, True, userid)

def get_post(id, userid, admin):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile, p.aceptable
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN everyman img ON img.creator = p.creator
        WHERE (p.aceptable = 1 OR 1 = """+ str(admin) +""" OR p.creator = """ + str(userid) +""") AND img.tipo = 'Perfil' AND p.tipo = 'Post' AND p.id = """ + str(id) + """;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile", "aceptable"], False, True, True, userid)[0]

def get_responses(id):
    responses = get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN tiempo t ON t.everyman = p.id
        JOIN respuesta r ON r.response = p.id
        JOIN everyman img ON img.creator = p.creator
        WHERE p.tipo = 'Respuesta' AND img.tipo = 'Perfil' AND r.responded = """ + str(id) + """
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile"], False, True, False)
    return not not responses, responses

def get_likes(id):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, u.semestre, u.correo
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN interes i ON i.user = u.matricula 
        WHERE p.tipo = 'Perfil' AND i.post = """ + str(id) + """;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "semestre", "correo"], True, False, True)

def get_noticias():
    return get_everyman("""
        SELECT n.id, n.titulo, n.body, n.imgfile
        FROM everyman n
        JOIN tiempo t ON t.everyman = n.id
        WHERE n.tipo = 'Anuncio'
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "imagen"], True, True, True)

def get_noticias_search(search):
    return get_everyman("""
        SELECT n.id, n.titulo, n.body, n.imgfile
        FROM everyman n
        JOIN tiempo t ON t.everyman = n.id
        WHERE n.tipo = 'Anuncio' AND (n.titulo LIKE '%""" + search + """%' OR n.body LIKE '%""" + search + """%')
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "imagen"], True, True, True)

def get_noticias_search_tags(search):
    return search_tags(get_noticias(), search)

def search_tags(searched, search):
    hastags = []
    for s in searched:
        for t in s["tags"]:
            if t.lower() == search.strip().lower():
                hastags.append(s)
    return hastags

def get_noticia(id):
    return get_everyman("""
        SELECT id, titulo, body, imgfile
        FROM everyman
        WHERE tipo = 'Anuncio' AND id=""" + str(id) + ";", ["id", "titulo", "body", "imagen"], False, True, True)[0]

def get_profile(id):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, u.semestre, u.correo
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        WHERE p.tipo = 'Perfil' AND p.creator = """ + str(id) + """;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "semestre", "correo"], False, False, True)[0]

def get_profiles():
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, u.semestre, u.correo
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        WHERE p.tipo = 'Perfil';
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "semestre", "correo"], True, False, True)

def get_posts_by_user(id, userid, admin):
    return get_everyman("""
        SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile
        FROM everyman p
        LEFT JOIN usuario u ON u.matricula = p.creator
        JOIN tiempo t ON t.everyman = p.id
        JOIN everyman img ON img.creator = p.creator
        WHERE (p.aceptable = 1 OR 1 = """+ str(admin) +""" OR p.creator = """ + str(userid) +""") AND p.tipo = 'Post' AND img.tipo = 'Perfil' AND p.creator = """ + str(id) + """
        ORDER BY t.año DESC, t.mes DESC, t.dia DESC, t.hora DESC, t.min DESC, t.seg DESC;
    """, ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile"], True, True, True, userid)

def add_edit_everyman(instruct, textinput, tags, image, edited, addtime=True):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute(instruct, textinput)
    conn.commit()
    newid = 0
    if edited:
        newid = textinput[-1]
    else:
        newid = cursor.lastrowid
    
    saved_image = None
    if image == "keepimage":
        pass
    elif image and image.filename:
        ext = os.path.splitext(image.filename)[1].lower()
        if ext in {'.jpg', '.jpeg', '.png', '.gif', '.webp'}:
            unique_name = f"{uuid.uuid4().hex}{ext}"
            image.save(os.path.join(UPLOAD_FOLDER, unique_name))
            saved_image = {
                'stored_as': unique_name,
                'original_name': secure_filename(image.filename)[:100],
                'url': f'uploads/{unique_name}',
            }
            cursor.execute("UPDATE everyman SET imgfile = ? WHERE id = ?", (saved_image["url"], newid))
            conn.commit()
    elif edited:
        cursor.execute("UPDATE everyman SET imgfile = NULL WHERE id = ?", (newid,))
        conn.commit()

    if tags:
        tags2 = []
        for tag in tags:
            tags2.append((newid, tag))
        if edited:
            cursor.execute("DELETE FROM tags WHERE tsuku = ?", (newid,))
        cursor.executemany("INSERT INTO tags (tsuku, term) VALUES (?, ?)", tags2)
        conn.commit()
    if addtime and not edited:
        print("time was made")
        now = datetime.datetime.now()
        cursor.execute("INSERT INTO tiempo (año, mes, dia, hora, min, seg, everyman) VALUES (?, ?, ?, ?, ?, ?, ?)", (now.year, now.month, now.day, now.hour, now.minute, now.second, newid,))
        conn.commit()
    cursor.close()
    conn.close()
    return newid

def remove_everyman(id):
    conn = __get_db()
    cursor = conn.cursor()
    cursor = conn.execute("DELETE FROM everyman WHERE id = ?", (id,))
    conn.commit()
    cursor.close()
    conn.close()

def add_post(creator, title, body, tags, image):
    instruct = "INSERT INTO everyman (tipo, titulo, body, creator) VALUES ('Post', ?, ?, ?)"
    values = (title, body, creator)
    return add_edit_everyman(instruct, values, tags, image, False)

def update_post(id, title, body, tags, image):
    instruct = "UPDATE everyman SET titulo=?, body=?, edited=1, aceptable=0 WHERE id = ?"
    values = (title, body, id)
    return add_edit_everyman(instruct, values, tags, image, True)

def update_profile(user, title, body, tags, image):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM everyman WHERE tipo = 'Perfil' AND creator = ?", (user,))
    id = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    instruct = "UPDATE everyman SET titulo=?, body=? WHERE id = ?"
    values = (title, body, id)
    add_edit_everyman(instruct, values, tags, image, True)

def update_user(id, career, semester):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuario SET carrera = ?, semestre = ? WHERE matricula = ?", (career, semester, id,))
    conn.commit()
    cursor.close()
    conn.close()

def add_reply(creator, body, image):
    instruct = "INSERT INTO everyman (tipo, titulo, body, creator) VALUES ('Respuesta', '', ?, ?)"
    values = (body, creator)
    return add_edit_everyman(instruct, values, [], image, False)

def add_reply_link(responded, response):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO respuesta (responded, response) VALUES (?, ?)", (responded, response,))
    conn.commit()
    cursor.close()
    conn.close()

def add_news(title, body, tags, image):
    instruct = "INSERT INTO everyman (tipo, aceptable, titulo, body) VALUES ('Anuncio', 1, ?, ?)"
    values = (title, body)
    return add_edit_everyman(instruct, values, tags, image, False)

def make_profile(nombre, creador):
    instruct = """
        INSERT INTO everyman (tipo, body, aceptable, titulo, creator) VALUES ('Perfil', '', 1, ?, ?) 
    """
    values = (nombre, creador)
    return add_edit_everyman(instruct, values, [], None, False, False)

def make_user(userdata):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuario (matricula, nombres, apepaterno, apematerno, carrera, semestre, psswrd) VALUES (?, ?, ?, ?, ?, ?, ?)", userdata)
    conn.commit()
    make_profile((userdata[1] + " " + userdata[2] + " " + userdata[3]), userdata[0])
    cursor.close()
    conn.close()

def get_user_login(matri, password):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT u.*, p.imgfile FROM usuario u JOIN everyman p ON p.creator = u.matricula WHERE p.tipo='Perfil' AND matricula=?", (matri,))
    usu = {"matricula":0, "nombres":"", "apepaterno":"", "apematerno":"", "semestre":0, "carrera":"", "correo":"", "psswrd":"", "adminuser": 0, "iconfile":""}
    loggedin = False
    fetchone = cursor.fetchone()
    if not fetchone is None:
        i = 0
        a = ["matricula", "nombres", "apepaterno", "apematerno", "semestre", "carrera", "correo", "psswrd", "adminuser", "iconfile"]
        usu = {}
        for f in fetchone:
            usu[a[i]] = f
            i+=1
        if usu["psswrd"] == password:
            loggedin = True
    cursor.close()
    conn.close()
    return usu, loggedin

def like_post(user, post):
    conn = __get_db()
    cursor = conn.cursor()
    print("liking")
    cursor.execute("INSERT INTO interes (post, user) VALUES (?, ?)", (post, user,))
    conn.commit()
    cursor.close()
    conn.close()

def unlike_post(user, post):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM interes WHERE post=? AND user=?", (post, user,))
    conn.commit()
    cursor.close()
    conn.close()

def request_socio(user, user2):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM amistad WHERE (friend1 = ? AND friend2 = ?) OR (friend1 = ? AND friend2 = ?)", (user, user2, user2, user))
    conn.commit()
    cursor.execute("INSERT INTO amistad (friend1, friend2) VALUES (?, ?)", (user, user2,))
    conn.commit()
    cursor.close()
    conn.close()

def rescind_socio(user, user2):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM amistad WHERE (friend1 = ? AND friend2 = ?) OR (friend1 = ? AND friend2 = ?)", (user, user2, user2, user))
    conn.commit()
    cursor.close()
    conn.close()

def accept_socio(user, user2):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM amistad WHERE (friend1 = ? AND friend2 = ?) OR (friend1 = ? AND friend2 = ?)", (user, user2, user2, user))
    conn.commit()
    cursor.execute("INSERT INTO amistad (friend1, friend2, aceptada1, aceptada2) VALUES (?, ?, 1, 1)", (user, user2,))
    conn.commit()
    cursor.close()
    conn.close()

def make_notif(user, post, text):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notif (post, user, descr) VALUES (?, ?, ?)", (post, user, text))
    conn.commit()
    cursor.close()
    conn.close()

def make_notifs_news(tags, id):
    conn = __get_db()
    cursor = conn.cursor()
    usertags = []
    for tag in tags:
        print(tag)
        cursor.execute("SELECT u.matricula FROM tags t JOIN everyman p ON t.tsuku = p.id JOIN usuario u ON u.matricula = p.creator WHERE p.tipo = 'Perfil' AND t.term = ?", (tag,))
        for a in cursor.fetchall():
            if any(usertag.get("user") == a[0] for usertag in usertags):
                id2 = next((i for i, usertag in enumerate(usertags) if usertag.get("user") == a[0]), None,)
                usertags[id2]["tags"] += ", " + tag
            else:
                usertags.append({"user":a[0],"tags":tag})
    for usertag in usertags:
        make_notif(usertag["user"], id, "Se publico una noticia con las siguientes temas que te interesan: " + usertag["tags"])
    cursor.close()
    conn.close()

def get_notif(user):
    conn = __get_db()
    cursor = conn.cursor()
    instruct = "SELECT post, descr, checked FROM notif WHERE user = ? ORDER BY rowid DESC;"
    cursor.execute(instruct, (user,))
    datos = cursor.fetchall()
    notifs = []
    for d in datos:
        cursor.execute("SELECT tipo FROM everyman WHERE id = ?", (d[0],))
        type = cursor.fetchone()[0]
        print(type)
        instruct2 = ""
        values = []
        if type == "Post":
            instruct2 = """SELECT p.id, p.titulo, p.body, p.creator, p.imgfile, CONCAT(u.nombres, ' ', u.apepaterno, ' ', u.apematerno), u.carrera, img.imgfile
                FROM everyman p
                LEFT JOIN usuario u ON u.matricula = p.creator
                JOIN everyman img ON img.creator = p.creator
                WHERE (p.aceptable = 1 OR p.creator = """ + str(224204735) +""") AND img.tipo = 'Perfil' AND p.id = """ + str(d[0]) + """;"""
            values = ["id", "titulo", "body", "creador", "imagen", "nombre", "carrera", "iconfile"]
        elif type == "Anuncio":
            instruct2 = """SELECT p.id, p.titulo, p.body, p.imgfile
                FROM everyman p
                WHERE (p.aceptable = 1 OR p.creator = """ + str(224204735) +""") AND p.id = """ + str(d[0]) + """;"""
            values = ["id", "titulo", "body", "imagen"]
        print(instruct2, values)
        evrmn = get_everyman(instruct2, values, True, True, True, 224204735)[0]
        evrmn["descr"] = d[1]
        evrmn["checked"] = d[2]
        notifs.append(evrmn)
    cursor.close()
    conn.close()
    return notifs

def get_notif_count(user):
    conn = __get_db()
    cursor = conn.cursor()
    instruct = "SELECT COUNT(*) FROM notif WHERE checked = 0 AND user = ?;"
    cursor.execute(instruct, (user,))
    dato = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return dato

def notif_check(id, loggedin, user):
    if loggedin:
        conn = __get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM notif WHERE user = ?", (user["matricula"],))
        check = cursor.fetchone()
        if not check is None:
            cursor.execute("SELECT tipo FROM everyman WHERE id = ?", (id,))
            notif = cursor.fetchone()
            cursor.execute("UPDATE notif SET checked = 1 WHERE post = ?", (id,))
            conn.commit()
            match notif[0]:
                case 'Post':
                    return "post"
                case 'Anuncio':
                    return "noticia"
        cursor.close()
        conn.close()
    return "index"

def allow_post(post):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE everyman SET aceptable=1 WHERE id=?", (post,))
    conn.commit()
    cursor.close()
    conn.close()

def onlyrequesting(users):
    newusers = []
    for user in users:
        if user["youaccept"] == 1 and user["iaccept"] == 0:
            newusers.append(user)
    return newusers

def onlysocios(users):
    newusers = []
    for user in users:
        if user["youaccept"] == 1 and user["iaccept"] == 1:
            newusers.append(user)
    return newusers

def get_messages(myuser, otheruser):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM frommetoyou WHERE (talker = ? AND listener = ?) OR (talker = ? AND listener = ?) ORDER BY id DESC", (myuser, otheruser, otheruser, myuser,))
    data = cursor.fetchall()
    messages = []
    for d in data:
        right = True
        if d[3] == otheruser and d[4] == myuser:
            right = False
        message = {"right": right, "message": d[1], "imagen": d[2]}
        if d[2].strip() == "":
            message["imagen"] = None
        messages.append(message)
    return messages

def make_message(myuser, otheruser, message, image):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO frommetoyou (mywords, talker, listener) VALUES (?, ?, ?)", (message, myuser, otheruser))
    conn.commit()
    newid = cursor.lastrowid    
    if image and image.filename:
        ext = os.path.splitext(image.filename)[1].lower()
        if ext in {'.jpg', '.jpeg', '.png', '.gif', '.webp'}:
            unique_name = f"{uuid.uuid4().hex}{ext}"
            image.save(os.path.join(UPLOAD_FOLDER, unique_name))
            saved_image = {
                'stored_as': unique_name,
                'original_name': secure_filename(image.filename)[:100],
                'url': f'uploads/{unique_name}',
            }
            cursor.execute("UPDATE frommetoyou SET imgfile = ? WHERE id = ?", (saved_image["url"], newid))
            conn.commit()
    cursor.execute("UPDATE amistad SET checked2 = 0 WHERE (friend1 = ? AND friend2 = ?)", (myuser, otheruser,))
    conn.commit()
    cursor.execute("UPDATE amistad SET checked1 = 0 WHERE (friend2 = ? AND friend1 = ?)", (myuser, otheruser,))
    conn.commit()
    cursor.close()
    conn.close()

def socio_notif(user):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM amistad WHERE (friend1 = ? OR friend2 = ?) AND (((checked1 = 0 AND friend1 = ?) OR (checked2 = 0 AND friend2 = ?)) OR ((friend1 = ? AND aceptada1 = 0 AND aceptada2 = 1) OR (friend2 = ? AND aceptada1 = 1 AND aceptada2 = 0)))", (user, user, user, user, user, user,))
    usernotifs = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return usernotifs

def check_messages(myuser, otheruser):
    conn = __get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE amistad SET checked1 = 1 WHERE (friend1 = ? AND friend2 = ?)", (myuser, otheruser,))
    conn.commit()
    cursor.execute("UPDATE amistad SET checked2 = 1 WHERE (friend2 = ? AND friend1 = ?)", (myuser, otheruser,))
    conn.commit()
    cursor.close()
    conn.close()

def reorder_check_messages(users):
    newusers = []
    for user in users:
        if user["checkmessages"]:
            newusers.append(user)
    for user in users:
        if not user["checkmessages"]:
            newusers.append(user)
    return newusers