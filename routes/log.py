@log_bp.route('/')
def list():
    logs = (Log
            .select(Log, User, Book)
            .join(User)
            .switch(Log)
            .join(Book)
            .order_by(Log.id))
    return render_template('log_list.html', title='読書記録一覧', items=logs)