<#
.SYNOPSIS
    Audits and optionally removes unattached Managed Disks and unassociated Public IPs.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory = $true)][string]$SubscriptionId
)

$ErrorActionPreference = 'Stop'
az account set --subscription $SubscriptionId

$unattachedDisks = az disk list --query "[?diskState=='Unattached']" | ConvertFrom-Json
foreach ($disk in $unattachedDisks) {
    if ($PSCmdlet.ShouldProcess($disk.id, "Delete unattached disk ($($disk.diskSizeGb) GB)")) {
        az disk delete --ids $disk.id --yes --no-wait
    }
}

$orphanPips = az network public-ip list --query "[?ipConfiguration==null]" | ConvertFrom-Json
foreach ($pip in $orphanPips) {
    if ($PSCmdlet.ShouldProcess($pip.id, "Delete unassociated Public IP ($($pip.ipAddress))")) {
        az network public-ip delete --ids $pip.id
    }
}

Write-Host ("Audit summary: {0} unattached disks, {1} orphaned public IPs." -f $unattachedDisks.Count, $orphanPips.Count)
