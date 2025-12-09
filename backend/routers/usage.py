from datetime import date as dt_date

@app.post("/usage/add")
async def add_usage(
    tap_liters: float = Form(...),
    shower_liters: float = Form(...),
    kitchen_liters: float = Form(...),
    washing_machine_liters: float = Form(...),
    db: Session = Depends(get_db)
):
    usage = WaterUsage(
        date=dt_date.today(),
        tap_liters=tap_liters,
        shower_liters=shower_liters,
        kitchen_liters=kitchen_liters,
        washing_machine_liters=washing_machine_liters
    )

    db.add(usage)
    db.commit()
    db.refresh(usage)

    return RedirectResponse("/", status_code=303)
