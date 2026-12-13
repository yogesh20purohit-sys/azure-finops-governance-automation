<#
.SYNOPSIS
    Deallocates non-production Azure VMs tagged for scheduled off-hours shutdown.
#>
[CmdletBinding()]
param(
    [string]$TargetTagName = "AutoShutdown",
    [string]$TargetTagValue = "true",
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'

$vms = az vm list --show-details --query "[?tags.$TargetTagName=='$TargetTagValue' && powerState=='VM running']" | ConvertFrom-Json

if (-not $vms -or $vms.Count -eq 0) {
    Write-Host "No running VMs matched tag $TargetTagName=$TargetTagValue."
    exit 0
}

foreach ($vm in $vms) {
    if ($DryRun) {
        Write-Host "[DRY-RUN] Would deallocate VM '$($vm.name)' in RG '$($vm.resourceGroup)'." -ForegroundColor Yellow
    }
    else {
        Write-Host "Deallocating VM '$($vm.name)' in RG '$($vm.resourceGroup)'..."
        az vm deallocate --resource-group $vm.resourceGroup --name $vm.name --no-wait
    }
}
