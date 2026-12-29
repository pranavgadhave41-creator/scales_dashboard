from django.shortcuts import render
import pandas as pd
import os


def home(request):

    file_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
        'sales.csv',
        'sales.csv'
    )

    df = pd.read_csv(file_path, sep=r'\s+', encoding='utf-8-sig')
    df.columns = df.columns.str.strip().str.lower()

    df['product'] = df['product'].str.strip()
    df['category'] = df['category'].str.strip().str.title()

    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    df = df.dropna(subset=['product', 'category', 'price', 'quantity'])

    df['revenue'] = df['price'] * df['quantity']

    category_sales = (
        df.groupby('category')['revenue']
        .sum()
        .sort_values(ascending=False)
    )

    product_report = (
        df.groupby(['product', 'category', 'price'], as_index=False)[['quantity', 'revenue']]
        .sum()
        .sort_values('revenue', ascending=False)
    )
    context = {
        'total_revenue': float(df['revenue'].sum()),
        'total_products': int(df['product'].nunique()),
        'average_revenue': float(df['revenue'].mean()) if len(df) else 0,
        'total_quantity': float(df['quantity'].sum()),
        'categories': category_sales.to_dict().items(),
        'products': product_report.to_dict('records'),
        'chart_data': {
            'labels': category_sales.index.tolist(),
            'values': category_sales.tolist(),
        },
    }

    return render(request, 'sales/dashboard.html', context)