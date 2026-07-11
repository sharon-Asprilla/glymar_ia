from database.database import SessionLocal
from database.models import User, Project
from auth.security import hash_password, verify_password


def get_user_by_email(email):
    db = SessionLocal()

    user = db.query(User).filter(User.email == email).first()

    db.close()

    return user


def create_user(username, email, password):
    db = SessionLocal()

    if db.query(User).filter(User.email == email).first():
        db.close()
        return False

    new_user = User(
        username=username,
        email=email,
        password=hash_password(password),
        plan="Free",
        tokens=5
    )

    db.add(new_user)
    db.commit()
    db.close()

    return True


def login_user(email, password):
    db = SessionLocal()

    user = db.query(User).filter(User.email == email).first()

    db.close()

    if not user:
        return None

    if verify_password(password, user.password):
        return user

    return None


def create_project(name, description, folder, owner_id):
    db = SessionLocal()

    project = Project(
        name=name,
        description=description,
        folder=folder,
        owner_id=owner_id
    )

    db.add(project)

    db.commit()

    db.close()


def get_projects(owner_id):
    db = SessionLocal()

    projects = db.query(Project).filter(
        Project.owner_id == owner_id
    ).all()

    db.close()

    return projects