import 'package:material_ui/material_ui.dart';

/// Chạy [load] một lần rồi hiện kết quả. Lỗi được báo lên [FlutterError],
/// người đọc chỉ thấy [errorText].
class FutureView<T extends Object> extends StatefulWidget {
  const FutureView({
    required this.load,
    required this.errorText,
    required this.builder,
    this.loading = const Center(child: CircularProgressIndicator()),
    super.key,
  });

  final Future<T> Function() load;
  final String errorText;
  final Widget Function(BuildContext context, T value) builder;

  /// Hiện trong lúc chờ.
  final Widget loading;

  @override
  State<FutureView<T>> createState() => _FutureViewState<T>();
}

class _FutureViewState<T extends Object> extends State<FutureView<T>> {
  late final Future<T> _future = _load();

  Future<T> _load() async {
    try {
      return await widget.load();
    } on Object catch (error, stack) {
      FlutterError.reportError(
        FlutterErrorDetails(exception: error, stack: stack),
      );
      rethrow;
    }
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder(
      future: _future,
      builder: (context, snapshot) {
        if (snapshot.hasError) return Center(child: Text(widget.errorText));
        final value = snapshot.data;
        if (value == null) return widget.loading;
        return widget.builder(context, value);
      },
    );
  }
}
