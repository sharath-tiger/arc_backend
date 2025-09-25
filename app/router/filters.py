from fastapi import APIRouter

router = APIRouter()

@router.get("/filters/product_type")
async def product_type():
    product_types=["C30","C20","P20","Balloon","C 5/6 ARM"]
    return {"data": product_types}

@router.get("/filters/state")
async def state():
    state=[
  'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware',
  'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky',
  'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi',
  'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico',
  'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania',
  'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont',
  'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'
]
    return {"data": state}

@router.get("/filters/property_type")
async def property_type():
    property_types=['Condo', 'Single Family']
    return {"data": property_types}