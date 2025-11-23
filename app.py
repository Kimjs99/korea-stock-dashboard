#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
한국거래소 주식 데이터 대시보드 - Flask 서버
공공데이터포털 API를 사용하여 주식 데이터를 가져와 상위 50개를 표시합니다.
"""

from flask import Flask, render_template, jsonify
from flask_cors import CORS
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app)

# API 설정
API_KEY = "1112e30aa79e4a52bda0948a26f98126439e384a5175da1dc99dff91466e3161"
API_BASE_URL = "https://apis.data.go.kr/1160100/service/GetStockSecuritiesInfoService/getStockPriceInfo"

def get_stock_data(bas_dt=None):
    """공공데이터포털 API에서 주식 데이터를 가져옵니다.
    
    Args:
        bas_dt: 기준일자 (YYYYMMDD 형식, 예: '20241120'). None이면 최신 데이터 조회
    """
    try:
        # API 호출 파라미터 설정
        params = {
            'serviceKey': API_KEY,
            'numOfRows': 10000,  # 최대한 많은 데이터 가져오기
            'pageNo': 1,
            'resultType': 'json'
        }
        
        # 날짜가 지정된 경우 basDt 파라미터 추가
        if bas_dt:
            params['basDt'] = bas_dt
        
        response = requests.get(API_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        
        # 응답 구조 확인
        if 'response' in data and 'body' in data['response']:
            body = data['response']['body']
            
            # items가 리스트인지 단일 객체인지 확인
            items = body.get('items', {})
            if isinstance(items, dict) and 'item' in items:
                # 단일 객체인 경우 리스트로 변환
                stock_list = items['item'] if isinstance(items['item'], list) else [items['item']]
            elif isinstance(items, list):
                stock_list = items
            else:
                stock_list = []
            
            return stock_list
        else:
            print("API 응답 구조 오류:", data)
            return []
            
    except requests.exceptions.RequestException as e:
        print(f"API 요청 오류: {e}")
        return []
    except Exception as e:
        print(f"데이터 처리 오류: {e}")
        return []

def get_top_stocks_by_price(limit=50, bas_dt=None):
    """가격이 가장 비싼 순서대로 주식을 정렬하여 반환합니다.
    
    Args:
        limit: 반환할 주식 개수
        bas_dt: 기준일자 (YYYYMMDD 형식)
    """
    stocks = get_stock_data(bas_dt)
    
    if not stocks:
        return []
    
    # 종가(clpr) 기준으로 정렬 (내림차순)
    # clpr가 문자열일 수 있으므로 숫자로 변환
    valid_stocks = []
    for stock in stocks:
        try:
            clpr = float(stock.get('clpr', 0))
            if clpr > 0:  # 유효한 가격만 포함
                valid_stocks.append(stock)
        except (ValueError, TypeError):
            continue
    
    # 종가 기준 내림차순 정렬
    sorted_stocks = sorted(valid_stocks, key=lambda x: float(x.get('clpr', 0)), reverse=True)
    
    # 상위 N개만 반환
    return sorted_stocks[:limit]

@app.route('/')
def index():
    """메인 대시보드 페이지"""
    return render_template('index.html')

@app.route('/api/stocks')
def api_stocks():
    """주식 데이터 API 엔드포인트
    
    Query Parameters:
        date: 기준일자 (YYYYMMDD 형식, 예: 20241120). 생략 시 최신 데이터
    """
    try:
        from flask import request
        date_param = request.args.get('date', None)
        
        # 날짜 형식 검증 (YYYYMMDD)
        if date_param:
            if len(date_param) != 8 or not date_param.isdigit():
                return jsonify({
                    'success': False,
                    'error': '날짜 형식이 올바르지 않습니다. YYYYMMDD 형식으로 입력하세요. (예: 20241120)'
                }), 400
        
        top_stocks = get_top_stocks_by_price(50, date_param)
        
        # 데이터 포맷팅
        formatted_stocks = []
        for stock in top_stocks:
            formatted_stock = {
                'rank': len(formatted_stocks) + 1,
                'code': stock.get('srtnCd', ''),
                'name': stock.get('itmsNm', ''),
                'market': stock.get('mrktCtg', ''),
                'price': int(float(stock.get('clpr', 0))),
                'change': int(float(stock.get('vs', 0))),
                'changeRate': float(stock.get('fltRt', 0)),
                'volume': int(float(stock.get('trqu', 0))),
                'marketCap': int(float(stock.get('mrktTotAmt', 0))),
                'date': stock.get('basDt', '')
            }
            formatted_stocks.append(formatted_stock)
        
        return jsonify({
            'success': True,
            'data': formatted_stocks,
            'count': len(formatted_stocks)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)

