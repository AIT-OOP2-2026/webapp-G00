from flask import Blueprint, render_template, request, redirect, url_for
from models import Loan
from datetime import datetime, timedelta

# Blueprintの作成
loan_bp = Blueprint('loan', __name__, url_prefix='/dates')


@loan_bp.route('/')
def list():
    
    # データ取得
    dates = Loan.select()

    return render_template('loan_list.html', title='貸出一覧', items=dates)


@loan_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    if request.method == 'POST':
        
        member = request.form['member']
        book = request.form['book']

        loan_date = datetime.now()

        due_date = loan_date + timedelta(days=7)

        Loan.create(member=member,book=book,loan_date=loan_date,due_date=due_date)
        return redirect(url_for('loan.list'))
    
    return render_template('loan_add.html')


@loan_bp.route('/edit/<int:loan>', methods=['GET', 'POST'])
def edit(date):
    loan = Loan.get_or_none(Loan.id == date)
    if not date:
        return redirect(url_for('loan.list'))

    if request.method == 'POST':
        Loan.name = request.form['name']
        Loan.age = request.form['age']
        Loan.save()
        return redirect(url_for('loan.list'))

    return render_template('loan_edit.html', date=date)