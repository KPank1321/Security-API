from fastapi import Depends, HTTPException, status
from app.core.security import verify_api_key



def require_admin(api_key: str = Depends(verify_api_key)):
    if api_key != "ADMIN123":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
