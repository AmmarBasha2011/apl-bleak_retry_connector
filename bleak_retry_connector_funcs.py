"""مولّد تلقائياً — مكتبة bleak_retry_connector لـ APL.

مكتبة bleak_retry_connector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bleak_retry_connector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLEAK_RETRY_CONNECTOR_FUNCS = {
    "بليك_إعادة_محاولة_كونيكتور_أغلق_ستال_كونيكتيونس": "bleak_retry_connector.close_stale_connections",
    "بليك_إعادة_محاولة_كونيكتور_أغلق_ستال_كونيكتيونس_حسب_ادريس": "bleak_retry_connector.close_stale_connections_by_address",
    "بليك_إعادة_محاولة_كونيكتور_إعادة_محاولة_بلويتوث_كونيكتيون_خطأ": "bleak_retry_connector.retry_bluetooth_connection_error",
    "بليك_إعادة_محاولة_كونيكتور_بل_ديفيك_ديسكريبتيون": "bleak_retry_connector.ble_device_description",
    "بليك_إعادة_محاولة_كونيكتور_بل_ديفيك_يملك_تشانجيد": "bleak_retry_connector.ble_device_has_changed",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_إيقاف_ديسكوفيري": "bleak_retry_connector.bluez.stop_discovery",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ادابتير_فروم_مسار": "bleak_retry_connector.bluez.adapter_from_path",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ادابتير_مسار_فروم_ديفيك_مسار": "bleak_retry_connector.bluez.adapter_path_from_device_path",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ادريس_إلى_بلويز_مسار": "bleak_retry_connector.bluez.address_to_bluez_path",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ادريس_فروم_مسار": "bleak_retry_connector.bluez.address_from_path",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_الوكاتيون_تشانج": "bleak_retry_connector.bluez.AllocationChange",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_الوكاتيون_تشانج_يفينت": "bleak_retry_connector.bluez.AllocationChangeEvent",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_الوكاتيونس": "bleak_retry_connector.bluez.Allocations",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_امسح_ذاكرة_مؤقتة": "bleak_retry_connector.bluez.clear_cache",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_انتظار_فور_ديسكونيكت": "bleak_retry_connector.bluez.wait_for_disconnect",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_انتظار_فور_ديفيك_إلى_ريبير": "bleak_retry_connector.bluez.wait_for_device_to_reappear",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بل_ديفيك_فروم_بروبيرتيس": "bleak_retry_connector.bluez.ble_device_from_properties",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير": "bleak_retry_connector.bluez.BleakSlotManager",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_احذف_ادابتير": "bleak_retry_connector.bluez.BleakSlotManager.remove_adapter",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_اسينك_سيتوب": "bleak_retry_connector.bluez.BleakSlotManager.async_setup",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_الوكات_سلوت": "bleak_retry_connector.bluez.BleakSlotManager.allocate_slot",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_جلب_الوكاتيونس": "bleak_retry_connector.bluez.BleakSlotManager.get_allocations",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_دياجنوستيكس": "bleak_retry_connector.bluez.BleakSlotManager.diagnostics",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_ريجيستير_ادابتير": "bleak_retry_connector.bluez.BleakSlotManager.register_adapter",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_ريجيستير_الوكاتيون_رد_نداء": "bleak_retry_connector.bluez.BleakSlotManager.register_allocation_callback",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_ريليس_سلوت": "bleak_retry_connector.bluez.BleakSlotManager.release_slot",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_بليك_سلوت_ماناجير_ونريجيستير_الوكاتيون_رد_نداء": "bleak_retry_connector.bluez.BleakSlotManager.unregister_allocation_callback",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_جلب_بلويز_ديفيك": "bleak_retry_connector.bluez.get_bluez_device",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_جلب_ديفيك": "bleak_retry_connector.bluez.get_device",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_جلب_ديفيك_حسب_ادابتير": "bleak_retry_connector.bluez.get_device_by_adapter",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_جلب_كونيكتيد_ديفيسيس": "bleak_retry_connector.bluez.get_connected_devices",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ديفيك_ساورك": "bleak_retry_connector.bluez.device_source",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_مسار_فروم_بل_ديفيك": "bleak_retry_connector.bluez.path_from_ble_device",
    "بليك_إعادة_محاولة_كونيكتور_بليك_ابورتيد_خطأ": "bleak_retry_connector.BleakAbortedError",
    "بليك_إعادة_محاولة_كونيكتور_بليك_اوت_من_كونيكتيون_سلوتس_خطأ": "bleak_retry_connector.BleakOutOfConnectionSlotsError",
    "بليك_إعادة_محاولة_كونيكتور_بليك_كلينت_ويث_سيرفيك_ذاكرة_مؤقتة": "bleak_retry_connector.BleakClientWithServiceCache",
    "بليك_إعادة_محاولة_كونيكتور_بليك_كلينت_ويث_سيرفيك_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "bleak_retry_connector.BleakClientWithServiceCache.clear_cache",
    "بليك_إعادة_محاولة_كونيكتور_بليك_كلينت_ويث_سيرفيك_ذاكرة_مؤقتة_ضبط_كونيكتيون_بارامس": "bleak_retry_connector.BleakClientWithServiceCache.set_connection_params",
    "بليك_إعادة_محاولة_كونيكتور_بليك_كلينت_ويث_سيرفيك_ذاكرة_مؤقتة_ضبط_مخزّن_سيرفيسيس": "bleak_retry_connector.BleakClientWithServiceCache.set_cached_services",
    "بليك_إعادة_محاولة_كونيكتور_بليك_كونيكتيون_خطأ": "bleak_retry_connector.BleakConnectionError",
    "بليك_إعادة_محاولة_كونيكتور_بليك_ماناجير_جلب_جلوبال_بلويز_ماناجير_تزامن": "bleak_retry_connector.bleak_manager.get_global_bluez_manager_sync",
    "بليك_إعادة_محاولة_كونيكتور_بليك_ماناجير_جلب_جلوبال_بلويز_ماناجير_ويث_مهلة": "bleak_retry_connector.bleak_manager.get_global_bluez_manager_with_timeout",
    "بليك_إعادة_محاولة_كونيكتور_بليك_نوت_فاوند_خطأ": "bleak_retry_connector.BleakNotFoundError",
    "بليك_إعادة_محاولة_كونيكتور_دبوس_ديسكونيكت_ديفيسيس": "bleak_retry_connector.dbus.disconnect_devices",
    "بليك_إعادة_محاولة_كونيكتور_ريستور_ديسكوفيريس": "bleak_retry_connector.restore_discoveries",
    "بليك_إعادة_محاولة_كونيكتور_ريستور_ديسكوفيريس_تزامن": "bleak_retry_connector.restore_discoveries_sync",
    "بليك_إعادة_محاولة_كونيكتور_كالكولات_باكوف_وقت": "bleak_retry_connector.calculate_backoff_time",
    "بليك_إعادة_محاولة_كونيكتور_يستابليش_كونيكتيون": "bleak_retry_connector.establish_connection",
}

BLEAK_RETRY_CONNECTOR_CONSTS = {
    "بليك_إعادة_محاولة_كونيكتور_ABORT_ادفيك": "bleak_retry_connector.ABORT_ADVICE",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_DBUS_باكوف_TIME": "bleak_retry_connector.BLEAK_DBUS_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_OUT_OF_SLOTS_باكوف_TIME": "bleak_retry_connector.BLEAK_OUT_OF_SLOTS_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_باكوف_TIME": "bleak_retry_connector.BLEAK_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_ترانسينت_LONG_باكوف_TIME": "bleak_retry_connector.BLEAK_TRANSIENT_LONG_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_ترانسينت_باكوف_TIME": "bleak_retry_connector.BLEAK_TRANSIENT_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_ترانسينت_ميديوم_باكوف_TIME": "bleak_retry_connector.BLEAK_TRANSIENT_MEDIUM_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_ديسكونيكتيد_باكوف_TIME": "bleak_retry_connector.BLEAK_DISCONNECTED_BACKOFF_TIME",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_سافيتي_مهلة": "bleak_retry_connector.BLEAK_SAFETY_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_BLEAK_مهلة": "bleak_retry_connector.BLEAK_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_IS_LINUX": "bleak_retry_connector.IS_LINUX",
    "بليك_إعادة_محاولة_كونيكتور_MAX_ترانسينت_يرورس": "bleak_retry_connector.MAX_TRANSIENT_ERRORS",
    "بليك_إعادة_محاولة_كونيكتور_MAX_كونيكت_محاولات": "bleak_retry_connector.MAX_CONNECT_ATTEMPTS",
    "بليك_إعادة_محاولة_كونيكتور_NO_RSSI_VALUE": "bleak_retry_connector.NO_RSSI_VALUE",
    "بليك_إعادة_محاولة_كونيكتور_OUT_OF_SLOTS_ادفيك": "bleak_retry_connector.OUT_OF_SLOTS_ADVICE",
    "بليك_إعادة_محاولة_كونيكتور_RSSI_سويتش_ثريشولد": "bleak_retry_connector.RSSI_SWITCH_THRESHOLD",
    "بليك_إعادة_محاولة_كونيكتور_افتراضي_محاولات": "bleak_retry_connector.DEFAULT_ATTEMPTS",
    "بليك_إعادة_محاولة_كونيكتور_بلويتوث_بروكسيس_URL": "bleak_retry_connector.BLUETOOTH_PROXIES_URL",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_IS_LINUX": "bleak_retry_connector.bluez.IS_LINUX",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_NO_RSSI_VALUE": "bleak_retry_connector.bluez.NO_RSSI_VALUE",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_RSSI_سويتش_ثريشولد": "bleak_retry_connector.bluez.RSSI_SWITCH_THRESHOLD",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ديسكونيكت_مهلة": "bleak_retry_connector.bluez.DISCONNECT_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_بلويز_ريبير_WAIT_ينتيرفال": "bleak_retry_connector.bluez.REAPPEAR_WAIT_INTERVAL",
    "بليك_إعادة_محاولة_كونيكتور_بليك_ماناجير_DBUS_كونيكت_مهلة": "bleak_retry_connector.bleak_manager.DBUS_CONNECT_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_بليك_ماناجير_IS_LINUX": "bleak_retry_connector.bleak_manager.IS_LINUX",
    "بليك_إعادة_محاولة_كونيكتور_دبوس_ديسكونيكت_مهلة": "bleak_retry_connector.dbus.DISCONNECT_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_ديسكونيكت_مهلة": "bleak_retry_connector.DISCONNECT_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_ديفيك_ميسينج_ادفيك": "bleak_retry_connector.DEVICE_MISSING_ADVICE",
    "بليك_إعادة_محاولة_كونيكتور_كونست_DBUS_كونيكت_مهلة": "bleak_retry_connector.const.DBUS_CONNECT_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_كونست_IS_LINUX": "bleak_retry_connector.const.IS_LINUX",
    "بليك_إعادة_محاولة_كونيكتور_كونست_NO_RSSI_VALUE": "bleak_retry_connector.const.NO_RSSI_VALUE",
    "بليك_إعادة_محاولة_كونيكتور_كونست_RSSI_سويتش_ثريشولد": "bleak_retry_connector.const.RSSI_SWITCH_THRESHOLD",
    "بليك_إعادة_محاولة_كونيكتور_كونست_ديسكونيكت_مهلة": "bleak_retry_connector.const.DISCONNECT_TIMEOUT",
    "بليك_إعادة_محاولة_كونيكتور_كونست_ريبير_WAIT_ينتيرفال": "bleak_retry_connector.const.REAPPEAR_WAIT_INTERVAL",
    "بليك_إعادة_محاولة_كونيكتور_كونيكتيون_ريجيكتيد_ادفيك": "bleak_retry_connector.CONNECTION_REJECTED_ADVICE",
    "بليك_إعادة_محاولة_كونيكتور_كونيكتيون_كانسيليد_ريجيكتيد_MAX_TIME": "bleak_retry_connector.CONNECTION_CANCELLED_REJECTED_MAX_TIME",
    "بليك_إعادة_محاولة_كونيكتور_كونيكتيون_كانسيليد_مهلة_ادفيك": "bleak_retry_connector.CONNECTION_CANCELLED_TIMEOUT_ADVICE",
    "بليك_إعادة_محاولة_كونيكتور_نورمال_ديسكونيكت": "bleak_retry_connector.NORMAL_DISCONNECT",
}

IMPORT_MODULES = ['bleak_retry_connector', 'bleak_retry_connector.bleak_manager', 'bleak_retry_connector.bluez', 'bleak_retry_connector.const', 'bleak_retry_connector.dbus']
IMPORT_CHECK = r"(?<![\w.])(?:bleak_retry_connector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLEAK_RETRY_CONNECTOR_HELP = [
    "# bleak_retry_connector - مكتبة bleak_retry_connector للغة APL",
]

_BLEAK_RETRY_CONNECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bleak_retry_connector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLEAK_RETRY_CONNECTOR_CONSTS:
        return BLEAK_RETRY_CONNECTOR_CONSTS[word]
    if word in BLEAK_RETRY_CONNECTOR_FUNCS:
        return BLEAK_RETRY_CONNECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLEAK_RETRY_CONNECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLEAK_RETRY_CONNECTOR_TOKEN.sub(_bleak_retry_connector_replace, text)
