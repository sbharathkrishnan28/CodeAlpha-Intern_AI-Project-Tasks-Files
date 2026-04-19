from app import create_app

app = create_app()

if __name__ == '__main__':
    # use_reloader=False: prevents double model loading (Flask debug reloader forks)
    # threaded=True: allows concurrent video streaming alongside API calls
    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True, use_reloader=False)
