#pragma once

#include "CoreMinimal.h"

#include "GameFramework/Character.h"

#include "PlayerCharacter.generated.h"

UCLASS()

class OPENWORLDCRIME_API APlayerCharacter : public ACharacter

{

    GENERATED_BODY()

public:

    APlayerCharacter();

protected:

    virtual void BeginPlay() override;

public:

    virtual void Tick(float DeltaTime) override;

    UPROPERTY(EditAnywhere, BlueprintReadWrite)

    float Health = 100.f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite)

    int WantedLevel = 0;

    UFUNCTION(BlueprintCallable)

    void AddWantedLevel(int Amount);

    UFUNCTION(BlueprintCallable)

    void RemoveWantedLevel(int Amount);

};#include "PlayerCharacter.h"

APlayerCharacter::APlayerCharacter()

{

    PrimaryActorTick.bCanEverTick = true;

}

void APlayerCharacter::BeginPlay()

{

    Super::BeginPlay();

}

void APlayerCharacter::Tick(float DeltaTime)

{

    Super::Tick(DeltaTime);

}

void APlayerCharacter::AddWantedLevel(int Amount)

{

    WantedLevel += Amount;

    WantedLevel = FMath::Clamp(WantedLevel,0,5);

}

void APlayerCharacter::RemoveWantedLevel(int Amount)

{

    WantedLevel -= Amount;

    WantedLevel = FMath::Clamp(WantedLevel,0,5);

}UENUM(BlueprintType)

enum class EWantedLevel : uint8

{

    None,

    OneStar,

    TwoStar,

    ThreeStar,

    FourStar,

    FiveStar

};UENUM(BlueprintType)

enum class ECivilianState : uint8

{

    Idle,

    Walking,

    Shopping,

    Working,

    Fleeing,

    CallingPolice

};UPROPERTY(EditAnywhere)

int MaxCivilianCount = 500;

UPROPERTY(EditAnywhere)
#pragma once

#include "CoreMinimal.h"

#include "ChaosWheeledVehiclePawn.h"

#include "CrimeVehicle.generated.h"

UCLASS()

class OPENWORLDCRIME_API ACrimeVehicle : public AChaosWheeledVehiclePawn

{

    GENERATED_BODY()

public:

    ACrimeVehicle();

protected:

    virtual void BeginPlay() override;

public:

    virtual void Tick(float DeltaTime) override;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="Vehicle")

    float Fuel = 100.0f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="Vehicle")

    float MaxFuel = 100.0f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="Vehicle")

    bool bEngineRunning = false;

    UFUNCTION(BlueprintCallable)

    void StartEngine();

    UFUNCTION(BlueprintCallable)

    void StopEngine();

    UFUNCTION(BlueprintCallable)

    void ConsumeFuel(float DeltaTime);

};
int MaxTrafficVehicles = 300;
#include "CrimeVehicle.h"

ACrimeVehicle::ACrimeVehicle()

{

    PrimaryActorTick.bCanEverTick = true;

}

void ACrimeVehicle::BeginPlay()

{

    Super::BeginPlay();

}

void ACrimeVehicle::Tick(float DeltaTime)

{

    Super::Tick(DeltaTime);

    if (bEngineRunning)

    {

        ConsumeFuel(DeltaTime);

    }

}

void ACrimeVehicle::StartEngine()

{

    if (Fuel > 0)

    {

        bEngineRunning = true;

    }

}

void ACrimeVehicle::StopEngine()

{

    bEngineRunning = false;

}

void ACrimeVehicle::ConsumeFuel(float DeltaTime)

{

    Fuel -= DeltaTime * 0.03f;

    if (Fuel <= 0)

    {

        Fuel = 0;

        StopEngine();

    }

}
UENUM(BlueprintType)

enum class EVehicleType : uint8

{

    Sedan,

    SUV,

    Pickup,

    SportsCar,

    SuperCar,

    Motorcycle,

    PoliceCruiser,

    SWATTruck,

    Ambulance

};
void APlayerCharacter::EnterVehicle(ACrimeVehicle* Vehicle)

{

    if (!Vehicle) return;

    AttachToActor(

        Vehicle,

        FAttachmentTransformRules::SnapToTargetNotIncludingScale

    );

    SetActorHiddenInGame(true);

    SetActorEnableCollision(false);

    Vehicle->StartEngine();

}
void APlayerCharacter::ExitVehicle()

{

    DetachFromActor(

        FDetachmentTransformRules::KeepWorldTransform

    );

    SetActorHiddenInGame(false);

    SetActorEnableCollision(true);

}
UPROPERTY(EditAnywhere)

float VehicleHealth = 1000.f;
void ACrimeVehicle::TakeVehicleDamage(float Damage)

{

    VehicleHealth -= Damage;

    if (VehicleHealth <= 0)

    {

        VehicleHealth = 0;

        // destroy vehicle

    }

}
UPROPERTY()

TArray<AActor*> RouteNodes;
if(Player->WantedLevel >= 2)

{

    PoliceVehicle->ActivateSiren();

    PoliceVehicle->Pursue(Player);

}
