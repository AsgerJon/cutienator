//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtCore5Compat: one ritual for each form.
#include <QtCore5Compat/qbinaryjson.h>
#include <QtCore5Compat/qtextcodec.h>

//  QTextCodec *Qt::codecForHtml(const QByteArray &ba)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_cute_codec_for_html(const QByteArray *ba) {
  return Qt::codecForHtml(*ba);
}

//  QJsonDocument QBinaryJson::fromBinaryData(const QByteArray &data,
//      DataValidation validation)
extern "C" Q_DECL_EXPORT
QJsonDocument *ritual_cute_from_binary_data(
    const QByteArray *data,
    int validation) {
  return new QJsonDocument(QBinaryJson::fromBinaryData(
      *data, static_cast<QBinaryJson::DataValidation>(validation)));
}

//  QByteArray QBinaryJson::toBinaryData(const QJsonDocument &document)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_to_binary_data(const QJsonDocument *document) {
  return new QByteArray(QBinaryJson::toBinaryData(*document));
}

//  QJsonDocument QBinaryJson::fromRawData(const char *data, int size,
//      DataValidation validation)
extern "C" Q_DECL_EXPORT
QJsonDocument *ritual_cute_from_raw_data(
    const char *data,
    int size,
    int validation) {
  return new QJsonDocument(QBinaryJson::fromRawData(
      data, size, static_cast<QBinaryJson::DataValidation>(validation)));
}

//  const char *QBinaryJson::toRawData(const QJsonDocument &document, int
//      *size), which hands over memory of 'malloc': copied and freed here.
#if QT_DEPRECATED_SINCE(6, 12)
#include <cstdlib>
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_to_raw_data(const QJsonDocument *document) {
  int size = 0;
  const char *data = QBinaryJson::toRawData(*document, &size);
  QByteArray *out = new QByteArray(data, size);
  std::free(const_cast<char *>(data));
  return out;
}
QT_WARNING_POP
#endif
