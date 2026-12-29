import 'package:biblepixel/data/progress_store.dart';
import 'package:shared_preferences_platform_interface/in_memory_shared_preferences_async.dart';
import 'package:shared_preferences_platform_interface/shared_preferences_async_platform_interface.dart';

/// Bộ nhớ tiến độ trống, thay cho bộ nhớ thật của máy.
Future<ProgressStore> memoryProgress() {
  SharedPreferencesAsyncPlatform.instance =
      InMemorySharedPreferencesAsync.empty();
  return ProgressStore.open();
}
