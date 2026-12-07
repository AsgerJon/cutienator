//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariant.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 34. Kept as it is when the
//  generator runs again.
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qchar.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qbitarray.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qlocale.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/quuid.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qline.h>
#include <QtCore/qrect.h>
#include <QtCore/qeasingcurve.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qcompare.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/QMetaType>

//  QVariant::QVariant()
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ev() {
  return new QVariant();
}

//  QVariant::~QVariant()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariantD1Ev(QVariant *self) {
  delete self;
}

//  QVariant::QVariant(QMetaType type, const void *copy)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E9QMetaTypePKv(
    const QMetaType *type,
    const void *copy) {
  return new QVariant(*type, copy);
}

//  QVariant::QVariant(const QVariant &other)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERKS_(const QVariant *other) {
  return new QVariant(*other);
}

//  QVariant::QVariant(int i)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ei(int i) {
  return new QVariant(i);
}

//  QVariant::QVariant(uint ui)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ej(uint ui) {
  return new QVariant(ui);
}

//  QVariant::QVariant(qlonglong ll)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ex(qlonglong ll) {
  return new QVariant(ll);
}

//  QVariant::QVariant(qulonglong ull)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ey(qulonglong ull) {
  return new QVariant(ull);
}

//  QVariant::QVariant(bool b)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Eb(bool b) {
  return new QVariant(b);
}

//  QVariant::QVariant(double d)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ed(double d) {
  return new QVariant(d);
}

//  QVariant::QVariant(float f)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1Ef(float f) {
  return new QVariant(f);
}

//  QVariant::QVariant(QChar qchar)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QChar(const QChar *qchar) {
  return new QVariant(*qchar);
}

//  QVariant::QVariant(QDate date)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QDate(const QDate *date) {
  return new QVariant(*date);
}

//  QVariant::QVariant(QTime time)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QTime(const QTime *time) {
  return new QVariant(*time);
}

//  QVariant::QVariant(const QBitArray &bitarray)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK9QBitArray(const QBitArray *bitarray) {
  return new QVariant(*bitarray);
}

//  QVariant::QVariant(QBitArray &&bitarray)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO9QBitArray(QBitArray *bitarray) {
  return new QVariant(std::move(*bitarray));
}

//  QVariant::QVariant(const QByteArray &bytearray)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK10QByteArray(const QByteArray *bytearray) {
  return new QVariant(*bytearray);
}

//  QVariant::QVariant(QByteArray &&bytearray)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO10QByteArray(QByteArray *bytearray) {
  return new QVariant(std::move(*bytearray));
}

//  QVariant::QVariant(const QDateTime &datetime)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK9QDateTime(const QDateTime *datetime) {
  return new QVariant(*datetime);
}

//  QVariant::QVariant(QDateTime &&datetime)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO9QDateTime(QDateTime *datetime) {
  return new QVariant(std::move(*datetime));
}

//  QVariant::QVariant(const QHash<QString, QVariant> &hash)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK5QHashI7QStringS_E(
    const QHash<QString, QVariant> *hash) {
  return new QVariant(*hash);
}

//  QVariant::QVariant(QHash<QString, QVariant> &&hash)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO5QHashI7QStringS_E(
    QHash<QString, QVariant> *hash) {
  return new QVariant(std::move(*hash));
}

//  QVariant::QVariant(const QJsonArray &jsonArray)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK10QJsonArray(const QJsonArray *jsonArray) {
  return new QVariant(*jsonArray);
}

//  QVariant::QVariant(QJsonArray &&jsonArray)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO10QJsonArray(QJsonArray *jsonArray) {
  return new QVariant(std::move(*jsonArray));
}

//  QVariant::QVariant(const QJsonObject &jsonObject)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK11QJsonObject(
    const QJsonObject *jsonObject) {
  return new QVariant(*jsonObject);
}

//  QVariant::QVariant(QJsonObject &&jsonObject)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO11QJsonObject(QJsonObject *jsonObject) {
  return new QVariant(std::move(*jsonObject));
}

//  QVariant::QVariant(const QList<QVariant> &list)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK5QListIS_E(const QList<QVariant> *list) {
  return new QVariant(*list);
}

//  QVariant::QVariant(QList<QVariant> &&list)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO5QListIS_E(QList<QVariant> *list) {
  return new QVariant(std::move(*list));
}

//  QVariant::QVariant(const QLocale &locale)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK7QLocale(const QLocale *locale) {
  return new QVariant(*locale);
}

//  QVariant::QVariant(QLocale &&locale)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO7QLocale(QLocale *locale) {
  return new QVariant(std::move(*locale));
}

//  QVariant::QVariant(const QMap<QString, QVariant> &map)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK4QMapI7QStringS_E(
    const QMap<QString, QVariant> *map) {
  return new QVariant(*map);
}

//  QVariant::QVariant(QMap<QString, QVariant> &&map)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO4QMapI7QStringS_E(
    QMap<QString, QVariant> *map) {
  return new QVariant(std::move(*map));
}

//  QVariant::QVariant(const QRegularExpression &re)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK18QRegularExpression(
    const QRegularExpression *re) {
  return new QVariant(*re);
}

//  QVariant::QVariant(QRegularExpression &&re)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO18QRegularExpression(
    QRegularExpression *re) {
  return new QVariant(std::move(*re));
}

//  QVariant::QVariant(const QString &string)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK7QString(const QString *string) {
  return new QVariant(*string);
}

//  QVariant::QVariant(QString &&string)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO7QString(QString *string) {
  return new QVariant(std::move(*string));
}

//  QVariant::QVariant(const QStringList &stringlist)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK5QListI7QStringE(
    const QList<QString> *stringlist) {
  return new QVariant(*stringlist);
}

//  QVariant::QVariant(QStringList &&stringlist)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO5QListI7QStringE(QStringList *stringlist) {
  return new QVariant(std::move(*stringlist));
}

//  QVariant::QVariant(const QUrl &url)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK4QUrl(const QUrl *url) {
  return new QVariant(*url);
}

//  QVariant::QVariant(QUrl &&url)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO4QUrl(QUrl *url) {
  return new QVariant(std::move(*url));
}

//  QVariant::QVariant(const QJsonValue &jsonValue)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK10QJsonValue(const QJsonValue *jsonValue) {
  return new QVariant(*jsonValue);
}

//  QVariant::QVariant(QJsonValue &&jsonValue)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO10QJsonValue(QJsonValue *jsonValue) {
  return new QVariant(std::move(*jsonValue));
}

//  QVariant::QVariant(const QModelIndex &modelIndex)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK11QModelIndex(
    const QModelIndex *modelIndex) {
  return new QVariant(*modelIndex);
}

//  QVariant::QVariant(QUuid uuid)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QUuid(const QUuid *uuid) {
  return new QVariant(*uuid);
}

//  QVariant::QVariant(QSize size)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QSize(const QSize *size) {
  return new QVariant(*size);
}

//  QVariant::QVariant(QSizeF size)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E6QSizeF(const QSizeF *size) {
  return new QVariant(*size);
}

//  QVariant::QVariant(QPoint pt)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E6QPoint(const QPoint *pt) {
  return new QVariant(*pt);
}

//  QVariant::QVariant(QPointF pt)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E7QPointF(const QPointF *pt) {
  return new QVariant(*pt);
}

//  QVariant::QVariant(QLine line)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QLine(const QLine *line) {
  return new QVariant(*line);
}

//  QVariant::QVariant(QLineF line)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E6QLineF(const QLineF *line) {
  return new QVariant(*line);
}

//  QVariant::QVariant(QRect rect)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E5QRect(const QRect *rect) {
  return new QVariant(*rect);
}

//  QVariant::QVariant(QRectF rect)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E6QRectF(const QRectF *rect) {
  return new QVariant(*rect);
}

//  QVariant::QVariant(const QEasingCurve &easing)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK12QEasingCurve(const QEasingCurve *easing) {
  return new QVariant(*easing);
}

//  QVariant::QVariant(QEasingCurve &&easing)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO12QEasingCurve(QEasingCurve *easing) {
  return new QVariant(std::move(*easing));
}

//  QVariant::QVariant(const QJsonDocument &jsonDocument)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK13QJsonDocument(
    const QJsonDocument *jsonDocument) {
  return new QVariant(*jsonDocument);
}

//  QVariant::QVariant(QJsonDocument &&jsonDocument)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO13QJsonDocument(
    QJsonDocument *jsonDocument) {
  return new QVariant(std::move(*jsonDocument));
}

//  QVariant::QVariant(const QPersistentModelIndex &modelIndex)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ERK21QPersistentModelIndex(
    const QPersistentModelIndex *modelIndex) {
  return new QVariant(*modelIndex);
}

//  QVariant::QVariant(QPersistentModelIndex &&modelIndex)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EO21QPersistentModelIndex(
    QPersistentModelIndex *modelIndex) {
  return new QVariant(std::move(*modelIndex));
}

#if !defined(QT_NO_CAST_FROM_ASCII)
//  QVariant::QVariant(const char *str)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EPKc(const char *str) {
  return new QVariant(str);
}
#endif  // !defined(QT_NO_CAST_FROM_ASCII)

//  QVariant::QVariant(QLatin1StringView string)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1E13QLatin1String(const QLatin1String *string) {
  return new QVariant(*string);
}

//  QVariant &QVariant::operator=(const QVariant &other)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantaSERKS_(QVariant *self, const QVariant *other) {
  return &(self->operator=(*other));
}

//  QVariant::QVariant(QVariant &&other)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1EOS_(QVariant *other) {
  return new QVariant(std::move(*other));
}

//  QVariant &QVariant::operator=(QVariant &&other)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantaSEOS_(QVariant *self, QVariant *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QVariant::swap(QVariant &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant4swapERS_(QVariant *self, QVariant *other) {
  self->swap(*other);
}

//  int QVariant::userType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QVariant8userTypeEv(const QVariant *self) {
  return self->userType();
}

//  int QVariant::typeId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QVariant6typeIdEv(const QVariant *self) {
  return self->typeId();
}

//  const char *QVariant::typeName() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK8QVariant8typeNameEv(const QVariant *self) {
  return self->typeName();
}

//  QMetaType QVariant::metaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK8QVariant8metaTypeEv(const QVariant *self) {
  return new QMetaType(self->metaType());
}

//  bool QVariant::canConvert(QMetaType targetType) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10canConvertE9QMetaType(
    const QVariant *self,
    const QMetaType *targetType) {
  return self->canConvert(*targetType);
}

//  bool QVariant::convert(QMetaType type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QVariant7convertE9QMetaType(
    QVariant *self,
    const QMetaType *type) {
  return self->convert(*type);
}

//  bool QVariant::canView(QMetaType targetType) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7canViewE9QMetaType(
    const QVariant *self,
    const QMetaType *targetType) {
  return self->canView(*targetType);
}

#if QT_DEPRECATED_SINCE(6, 0)
//  bool QVariant::canConvert(int targetTypeId) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10canConvertEi(
    const QVariant *self,
    int targetTypeId) {
  return self->canConvert(targetTypeId);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  bool QVariant::convert(int targetTypeId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QVariant7convertEi(QVariant *self, int targetTypeId) {
  return self->convert(targetTypeId);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  bool QVariant::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7isValidEv(const QVariant *self) {
  return self->isValid();
}

//  bool QVariant::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant6isNullEv(const QVariant *self) {
  return self->isNull();
}

//  void QVariant::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant5clearEv(QVariant *self) {
  self->clear();
}

//  void QVariant::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant6detachEv(QVariant *self) {
  self->detach();
}

//  bool QVariant::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10isDetachedEv(const QVariant *self) {
  return self->isDetached();
}

//  int QVariant::toInt(bool *ok) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QVariant5toIntEPb(const QVariant *self, bool *ok) {
  return self->toInt(ok);
}

//  uint QVariant::toUInt(bool *ok) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK8QVariant6toUIntEPb(const QVariant *self, bool *ok) {
  return self->toUInt(ok);
}

//  qlonglong QVariant::toLongLong(bool *ok) const
extern "C" Q_DECL_EXPORT
qlonglong ritual_ZNK8QVariant10toLongLongEPb(
    const QVariant *self,
    bool *ok) {
  return self->toLongLong(ok);
}

//  qulonglong QVariant::toULongLong(bool *ok) const
extern "C" Q_DECL_EXPORT
qulonglong ritual_ZNK8QVariant11toULongLongEPb(
    const QVariant *self,
    bool *ok) {
  return self->toULongLong(ok);
}

//  bool QVariant::toBool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant6toBoolEv(const QVariant *self) {
  return self->toBool();
}

//  double QVariant::toDouble(bool *ok) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK8QVariant8toDoubleEPb(const QVariant *self, bool *ok) {
  return self->toDouble(ok);
}

//  float QVariant::toFloat(bool *ok) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK8QVariant7toFloatEPb(const QVariant *self, bool *ok) {
  return self->toFloat(ok);
}

//  qreal QVariant::toReal(bool *ok) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK8QVariant6toRealEPb(const QVariant *self, bool *ok) {
  return self->toReal(ok);
}

//  QByteArray QVariant::toByteArray() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK8QVariant11toByteArrayEv(const QVariant *self) {
  return new QByteArray(self->toByteArray());
}

//  QBitArray QVariant::toBitArray() const
extern "C" Q_DECL_EXPORT
QBitArray *ritual_ZNK8QVariant10toBitArrayEv(const QVariant *self) {
  return new QBitArray(self->toBitArray());
}

//  QString QVariant::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QVariant8toStringEv(const QVariant *self) {
  return new QString(self->toString());
}

//  QStringList QVariant::toStringList() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QVariant12toStringListEv(const QVariant *self) {
  return new QList<QString>(self->toStringList());
}

//  QChar QVariant::toChar() const
extern "C" Q_DECL_EXPORT
QChar *ritual_ZNK8QVariant6toCharEv(const QVariant *self) {
  return new QChar(self->toChar());
}

//  QDate QVariant::toDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK8QVariant6toDateEv(const QVariant *self) {
  return new QDate(self->toDate());
}

//  QTime QVariant::toTime() const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK8QVariant6toTimeEv(const QVariant *self) {
  return new QTime(self->toTime());
}

//  QDateTime QVariant::toDateTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK8QVariant10toDateTimeEv(const QVariant *self) {
  return new QDateTime(self->toDateTime());
}

//  QList<QVariant> QVariant::toList() const
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZNK8QVariant6toListEv(const QVariant *self) {
  return new QList<QVariant>(self->toList());
}

//  QMap<QString, QVariant> QVariant::toMap() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK8QVariant5toMapEv(const QVariant *self) {
  return new QMap<QString, QVariant>(self->toMap());
}

//  QHash<QString, QVariant> QVariant::toHash() const
extern "C" Q_DECL_EXPORT
QHash<QString, QVariant> *ritual_ZNK8QVariant6toHashEv(
    const QVariant *self) {
  return new QHash<QString, QVariant>(self->toHash());
}

//  QPoint QVariant::toPoint() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK8QVariant7toPointEv(const QVariant *self) {
  return new QPoint(self->toPoint());
}

//  QPointF QVariant::toPointF() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK8QVariant8toPointFEv(const QVariant *self) {
  return new QPointF(self->toPointF());
}

//  QRect QVariant::toRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK8QVariant6toRectEv(const QVariant *self) {
  return new QRect(self->toRect());
}

//  QSize QVariant::toSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK8QVariant6toSizeEv(const QVariant *self) {
  return new QSize(self->toSize());
}

//  QSizeF QVariant::toSizeF() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK8QVariant7toSizeFEv(const QVariant *self) {
  return new QSizeF(self->toSizeF());
}

//  QLine QVariant::toLine() const
extern "C" Q_DECL_EXPORT
QLine *ritual_ZNK8QVariant6toLineEv(const QVariant *self) {
  return new QLine(self->toLine());
}

//  QLineF QVariant::toLineF() const
extern "C" Q_DECL_EXPORT
QLineF *ritual_ZNK8QVariant7toLineFEv(const QVariant *self) {
  return new QLineF(self->toLineF());
}

//  QRectF QVariant::toRectF() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QVariant7toRectFEv(const QVariant *self) {
  return new QRectF(self->toRectF());
}

//  QLocale QVariant::toLocale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK8QVariant8toLocaleEv(const QVariant *self) {
  return new QLocale(self->toLocale());
}

#if QT_CONFIG(regularexpression)
//  QRegularExpression QVariant::toRegularExpression() const
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_ZNK8QVariant19toRegularExpressionEv(
    const QVariant *self) {
  return new QRegularExpression(self->toRegularExpression());
}
#endif  // QT_CONFIG(regularexpression)

#if QT_CONFIG(easingcurve)
//  QEasingCurve QVariant::toEasingCurve() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK8QVariant13toEasingCurveEv(const QVariant *self) {
  return new QEasingCurve(self->toEasingCurve());
}
#endif  // QT_CONFIG(easingcurve)

//  QUuid QVariant::toUuid() const
extern "C" Q_DECL_EXPORT
QUuid *ritual_ZNK8QVariant6toUuidEv(const QVariant *self) {
  return new QUuid(self->toUuid());
}

//  QUrl QVariant::toUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK8QVariant5toUrlEv(const QVariant *self) {
  return new QUrl(self->toUrl());
}

//  QJsonValue QVariant::toJsonValue() const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK8QVariant11toJsonValueEv(const QVariant *self) {
  return new QJsonValue(self->toJsonValue());
}

//  QJsonObject QVariant::toJsonObject() const
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZNK8QVariant12toJsonObjectEv(const QVariant *self) {
  return new QJsonObject(self->toJsonObject());
}

//  QJsonArray QVariant::toJsonArray() const
extern "C" Q_DECL_EXPORT
QJsonArray *ritual_ZNK8QVariant11toJsonArrayEv(const QVariant *self) {
  return new QJsonArray(self->toJsonArray());
}

//  QJsonDocument QVariant::toJsonDocument() const
extern "C" Q_DECL_EXPORT
QJsonDocument *ritual_ZNK8QVariant14toJsonDocumentEv(const QVariant *self) {
  return new QJsonDocument(self->toJsonDocument());
}

#if QT_CONFIG(itemmodel)
//  QModelIndex QVariant::toModelIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK8QVariant12toModelIndexEv(const QVariant *self) {
  return new QModelIndex(self->toModelIndex());
}
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
//  QPersistentModelIndex QVariant::toPersistentModelIndex() const
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZNK8QVariant22toPersistentModelIndexEv(
    const QVariant *self) {
  return new QPersistentModelIndex(self->toPersistentModelIndex());
}
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_DATASTREAM)
//  void QVariant::load(QDataStream &ds)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant4loadER11QDataStream(
    QVariant *self,
    QDataStream *ds) {
  self->load(*ds);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QVariant::save(QDataStream &ds) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QVariant4saveER11QDataStream(
    const QVariant *self,
    QDataStream *ds) {
  self->save(*ds);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if QT_DEPRECATED_SINCE(6, 0)
//  QVariant::QVariant(Type type)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ENS_4TypeE(QVariant::Type type) {
  return new QVariant(type);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  Type QVariant::type() const
extern "C" Q_DECL_EXPORT
QVariant::Type ritual_ZNK8QVariant4typeEv(const QVariant *self) {
  return self->type();
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  const char *QVariant::typeToName(int typeId)
extern "C" Q_DECL_EXPORT
const char *ritual_ZN8QVariant10typeToNameEi(int typeId) {
  return QVariant::typeToName(typeId);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  Type QVariant::nameToType(const char *name)
extern "C" Q_DECL_EXPORT
QVariant::Type ritual_ZN8QVariant10nameToTypeEPKc(const char *name) {
  return QVariant::nameToType(name);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  void *QVariant::data()
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QVariant4dataEv(QVariant *self) {
  return self->data();
}

//  const void *QVariant::constData() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK8QVariant9constDataEv(const QVariant *self) {
  return self->constData();
}

//  const void *QVariant::data() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK8QVariant4dataEv(const QVariant *self) {
  return self->data();
}

//  void QVariant::setValue(const QVariant &avalue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant8setValueERKS_(
    QVariant *self,
    const QVariant *avalue) {
  self->setValue(*avalue);
}

//  void QVariant::setValue(QVariant &&avalue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant8setValueEOS_(QVariant *self, QVariant *avalue) {
  self->setValue(std::move(*avalue));
}

//  QVariant QVariant::fromMetaType(QMetaType type, const void *copy)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariant12fromMetaTypeE9QMetaTypePKv(
    const QMetaType *type,
    const void *copy) {
  return new QVariant(QVariant::fromMetaType(*type, copy));
}

//  QPartialOrdering QVariant::compare(const QVariant &lhs, const QVariant
//      &rhs)
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_ZN8QVariant7compareERKS_S1_(
    const QVariant *lhs,
    const QVariant *rhs) {
  return new QPartialOrdering(QVariant::compare(*lhs, *rhs));
}

//  bool operator==(const QVariant &lhs, const QVariant &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8QVariantS1_(const QVariant *lhs, const QVariant *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QVariant &lhs, const QVariant &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8QVariantS1_(const QVariant *lhs, const QVariant *rhs) {
  return operator!=(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug QVariant::qdebugHelper(QDebug a0) const
extern "C" Q_DECL_EXPORT
QDebug *ritual_ZNK8QVariant12qdebugHelperE6QDebug(
    const QVariant *self,
    const QDebug *a0) {
  return new QDebug(self->qdebugHelper(*a0));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QVariant QVariant::moveConstruct(QMetaType type, void *data)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariant13moveConstructE9QMetaTypePv(
    const QMetaType *type,
    void *data) {
  return new QVariant(QVariant::moveConstruct(*type, data));
}

//  QVariant QVariant::copyConstruct(QMetaType type, const void *data)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariant13copyConstructE9QMetaTypePKv(
    const QMetaType *type,
    const void *data) {
  return new QVariant(QVariant::copyConstruct(*type, data));
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)
//  void QVariant::create(int type, const void *copy)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant6createEiPKv(
    QVariant *self,
    int type,
    const void *copy) {
  self->create(type, copy);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)
//  void QVariant::create(QMetaType type, const void *copy)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant6createE9QMetaTypePKv(
    QVariant *self,
    const QMetaType *type,
    const void *copy) {
  self->create(*type, copy);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)
//  bool QVariant::convert(int type, void *ptr) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7convertEiPv(
    const QVariant *self,
    int type,
    void *ptr) {
  return self->convert(type, ptr);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)
//  bool QVariant::view(int type, void *ptr)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QVariant4viewEiPv(QVariant *self, int type, void *ptr) {
  return self->view(type, ptr);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 16)

//  bool QVariant::equals(const QVariant &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant6equalsERKS_(
    const QVariant *self,
    const QVariant *other) {
  return self->equals(*other);
}

//  QVariant::QVariant(std::in_place_t a0, QMetaType type)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN8QVariantC1ESt10in_place_t9QMetaType(
    const std::in_place_t *a0,
    const QMetaType *type) {
  return new QVariant(*a0, *type);
}

//  void *QVariant::prepareForEmplace(QMetaType type)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QVariant17prepareForEmplaceE9QMetaType(
    QVariant *self,
    const QMetaType *type) {
  return self->prepareForEmplace(*type);
}

//  DataPtr &QVariant::data_ptr()
extern "C" Q_DECL_EXPORT
QVariant::DataPtr *ritual_ZN8QVariant8data_ptrEv(QVariant *self) {
  return &(self->data_ptr());
}

//  const DataPtr &QVariant::data_ptr() const
extern "C" Q_DECL_EXPORT
const QVariant::DataPtr *ritual_ZNK8QVariant8data_ptrEv(
    const QVariant *self) {
  return &(self->data_ptr());
}

//  QList<QVariant>::QList()
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_list_make_QVariant() {
  return new QList<QVariant>();
}

//  void QList<QVariant>::append(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QVariant(
    QList<QVariant> *self,
    const QVariant *element) {
  self->append(*element);
}

//  qsizetype QList<QVariant>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QVariant(const QList<QVariant> *self) {
  return self->size();
}

//  const QVariant &QList<QVariant>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_list_at_QVariant(
    const QList<QVariant> *self,
    long long index) {
  return new QVariant(self->at(index));
}

//  QList<QVariant>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QVariant(QList<QVariant> *self) {
  delete self;
}

//  QHash<QString, QVariant>: QHash<QString, QVariant>()
extern "C" Q_DECL_EXPORT
QHash<QString, QVariant> *ritual_map_make_QHash_QString_QVariant() {
  return new QHash<QString, QVariant>();
}

//  QHash<QString, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QVariant(
    QHash<QString, QVariant> *self,
    const QString *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  QHash<QString, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QVariant(
    const QHash<QString, QVariant> *self) {
  return self->size();
}

//  QHash<QString, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QHash_QString_QVariant(
    const QHash<QString, QVariant> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QHash_QString_QVariant(
    const QHash<QString, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QHash<QString, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QVariant(
    const QHash<QString, QVariant> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QHash_QString_QVariant(
    const QHash<QString, QVariant> *self,
    const QString *key) {
  return new QVariant(self->value(*key));
}

//  QHash<QString, QVariant>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QVariant(QHash<QString, QVariant> *self) {
  delete self;
}

//  QMap<QString, QVariant>: QMap<QString, QVariant>()
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_map_make_QMap_QString_QVariant() {
  return new QMap<QString, QVariant>();
}

//  QMap<QString, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QVariant(
    QMap<QString, QVariant> *self,
    const QString *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QVariant(
    const QMap<QString, QVariant> *self) {
  return self->size();
}

//  QMap<QString, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMap_QString_QVariant(
    const QMap<QString, QVariant> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QMap_QString_QVariant(
    const QMap<QString, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMap<QString, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QVariant(
    const QMap<QString, QVariant> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QMap_QString_QVariant(
    const QMap<QString, QVariant> *self,
    const QString *key) {
  return new QVariant(self->value(*key));
}

//  QMap<QString, QVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QVariant(QMap<QString, QVariant> *self) {
  delete self;
}

//  QMap<int, QVariant>: QMap<int, QVariant>()
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_map_make_QMap_int_QVariant() {
  return new QMap<int, QVariant>();
}

//  QMap<int, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QVariant(
    QMap<int, QVariant> *self,
    int key,
    const QVariant *value) {
  self->insert(key, *value);
}

//  QMap<int, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QVariant(
    const QMap<int, QVariant> *self) {
  return self->size();
}

//  QMap<int, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QVariant(
    const QMap<int, QVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QMap_int_QVariant(
    const QMap<int, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMap<int, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QVariant(
    const QMap<int, QVariant> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QMap_int_QVariant(
    const QMap<int, QVariant> *self,
    int key) {
  return new QVariant(self->value(key));
}

//  QMap<int, QVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QVariant(QMap<int, QVariant> *self) {
  delete self;
}

//  bool QVariant::canConvert<int>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10canConvertIiEEbv(const QVariant *self) {
  return self->canConvert<int>();
}

//  bool QVariant::canConvert<double>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10canConvertIdEEbv(const QVariant *self) {
  return self->canConvert<double>();
}

//  bool QVariant::canConvert<bool>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10canConvertIbEEbv(const QVariant *self) {
  return self->canConvert<bool>();
}

//  bool QVariant::canConvert<QString>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant10canConvertI7QStringEEbv(const QVariant *self) {
  return self->canConvert<QString>();
}

//  bool QVariant::canView<int>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7canViewIiEEbv(const QVariant *self) {
  return self->canView<int>();
}

//  bool QVariant::canView<double>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7canViewIdEEbv(const QVariant *self) {
  return self->canView<double>();
}

//  bool QVariant::canView<bool>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7canViewIbEEbv(const QVariant *self) {
  return self->canView<bool>();
}

//  bool QVariant::canView<QString>() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QVariant7canViewI7QStringEEbv(const QVariant *self) {
  return self->canView<QString>();
}

//  static QVariant QVariant::fromValue<int>(const int &value)
extern "C" Q_DECL_EXPORT
QVariant * ritual_ZN8QVariant9fromValueIiEENSt9enable_ifIXaasr3stdE23is_copy_constructible_vIT_Esr3stdE17is_destructible_vIS2_EES_E4typeERKS2_(int value) {
  return new QVariant(QVariant::fromValue<int>(value));
}

//  static QVariant QVariant::fromValue<double>(const double &value)
extern "C" Q_DECL_EXPORT
QVariant * ritual_ZN8QVariant9fromValueIdEENSt9enable_ifIXaasr3stdE23is_copy_constructible_vIT_Esr3stdE17is_destructible_vIS2_EES_E4typeERKS2_(double value) {
  return new QVariant(QVariant::fromValue<double>(value));
}

//  static QVariant QVariant::fromValue<bool>(const bool &value)
extern "C" Q_DECL_EXPORT
QVariant * ritual_ZN8QVariant9fromValueIbEENSt9enable_ifIXaasr3stdE23is_copy_constructible_vIT_Esr3stdE17is_destructible_vIS2_EES_E4typeERKS2_(bool value) {
  return new QVariant(QVariant::fromValue<bool>(value));
}

//  static QVariant QVariant::fromValue<QString>(const QString &value)
extern "C" Q_DECL_EXPORT
QVariant * ritual_ZN8QVariant9fromValueI7QStringEENSt9enable_ifIXaasr3stdE23is_copy_constructible_vIT_Esr3stdE17is_destructible_vIS3_EES_E4typeERKS3_(const QString * value) {
  return new QVariant(QVariant::fromValue<QString>(*value));
}

//  static QVariant QVariant::fromValue<QByteArray>(const QByteArray &value)
extern "C" Q_DECL_EXPORT
QVariant * ritual_ZN8QVariant9fromValueI10QByteArrayEENSt9enable_ifIXaasr3stdE23is_copy_constructible_vIT_Esr3stdE17is_destructible_vIS3_EES_E4typeERKS3_(const QByteArray * value) {
  return new QVariant(QVariant::fromValue<QByteArray>(*value));
}

//  void QVariant::setValue<int, void>(int &&avalue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant8setValueIivEEvOT_(QVariant *self, int value) {
  self->setValue<int>(int(value));
}

//  void QVariant::setValue<double, void>(double &&avalue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant8setValueIdvEEvOT_(QVariant *self, double value) {
  self->setValue<double>(double(value));
}

//  void QVariant::setValue<bool, void>(bool &&avalue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant8setValueIbvEEvOT_(QVariant *self, bool value) {
  self->setValue<bool>(bool(value));
}

//  void QVariant::setValue<QString, void>(QString &&avalue)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant8setValueI7QStringvEEvOT_(QVariant *self, const QString * value) {
  self->setValue<QString>(QString(*value));
}

//  int *QVariant::typedData<int>()
extern "C" Q_DECL_EXPORT
int * ritual_ZN8QVariant9typedDataIiEEPT_v(QVariant *self) {
  return self->typedData<int>();
}

//  double *QVariant::typedData<double>()
extern "C" Q_DECL_EXPORT
double * ritual_ZN8QVariant9typedDataIdEEPT_v(QVariant *self) {
  return self->typedData<double>();
}

//  bool *QVariant::typedData<bool>()
extern "C" Q_DECL_EXPORT
bool * ritual_ZN8QVariant9typedDataIbEEPT_v(QVariant *self) {
  return self->typedData<bool>();
}

//  QString *QVariant::typedData<QString>()
extern "C" Q_DECL_EXPORT
QString * ritual_ZN8QVariant9typedDataI7QStringEEPT_v(QVariant *self) {
  return self->typedData<QString>();
}

//  const int *QVariant::typedData<int>() const
extern "C" Q_DECL_EXPORT
const int * ritual_ZNK8QVariant9typedDataIiEEPKT_v(const QVariant *self) {
  return self->typedData<int>();
}

//  const double *QVariant::typedData<double>() const
extern "C" Q_DECL_EXPORT
const double * ritual_ZNK8QVariant9typedDataIdEEPKT_v(const QVariant *self) {
  return self->typedData<double>();
}

//  const bool *QVariant::typedData<bool>() const
extern "C" Q_DECL_EXPORT
const bool * ritual_ZNK8QVariant9typedDataIbEEPKT_v(const QVariant *self) {
  return self->typedData<bool>();
}

//  const QString *QVariant::typedData<QString>() const
extern "C" Q_DECL_EXPORT
const QString * ritual_ZNK8QVariant9typedDataI7QStringEEPKT_v(const QVariant *self) {
  return self->typedData<QString>();
}

//  int QVariant::value<int>() const &
extern "C" Q_DECL_EXPORT
int ritual_ZNKR8QVariant5valueIiEET_v(const QVariant *self) {
  return self->value<int>();
}

//  double QVariant::value<double>() const &
extern "C" Q_DECL_EXPORT
double ritual_ZNKR8QVariant5valueIdEET_v(const QVariant *self) {
  return self->value<double>();
}

//  bool QVariant::value<bool>() const &
extern "C" Q_DECL_EXPORT
bool ritual_ZNKR8QVariant5valueIbEET_v(const QVariant *self) {
  return self->value<bool>();
}

//  QString QVariant::value<QString>() const &
extern "C" Q_DECL_EXPORT
QString * ritual_ZNKR8QVariant5valueI7QStringEET_v(const QVariant *self) {
  return new QString(self->value<QString>());
}

//  QByteArray QVariant::value<QByteArray>() const &
extern "C" Q_DECL_EXPORT
QByteArray * ritual_ZNKR8QVariant5valueI10QByteArrayEET_v(const QVariant *self) {
  return new QByteArray(self->value<QByteArray>());
}

//  int QVariant::view<int>()
extern "C" Q_DECL_EXPORT
int ritual_ZN8QVariant4viewIiEET_v(QVariant *self) {
  return self->view<int>();
}

//  double QVariant::view<double>()
extern "C" Q_DECL_EXPORT
double ritual_ZN8QVariant4viewIdEET_v(QVariant *self) {
  return self->view<double>();
}

//  bool QVariant::view<bool>()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QVariant4viewIbEET_v(QVariant *self) {
  return self->view<bool>();
}

//  QString QVariant::view<QString>()
extern "C" Q_DECL_EXPORT
QString * ritual_ZN8QVariant4viewI7QStringEET_v(QVariant *self) {
  return new QString(self->view<QString>());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Private QVariant::d
extern "C" Q_DECL_EXPORT
QVariant::Private *ritual_get_8QVariant1d(QVariant *self) {
  return &self->d;
}

//  writes the data member Private QVariant::d
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant1d(QVariant *self, const QVariant::Private *value) {
  self->d = *value;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QVariant::Private>, which the cute class calls; written as the generator
//  writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QVariant::Private>: QHash<int, QVariant::Private>()
extern "C" Q_DECL_EXPORT
QHash<int, QVariant::Private> *ritual_map_make_QHash_int_QVariant() {
  return new QHash<int, QVariant::Private>();
}

//  QHash<int, QVariant::Private>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QVariant(
    QHash<int, QVariant::Private> *self,
    int key,
    const QVariant::Private *value) {
  self->insert(key, *value);
}

//  QHash<int, QVariant::Private>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QVariant(
    const QHash<int, QVariant::Private> *self) {
  return self->size();
}

//  QHash<int, QVariant::Private>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QVariant(
    const QHash<int, QVariant::Private> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QVariant::Private>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant::Private *ritual_map_value_QHash_int_QVariant(
    const QHash<int, QVariant::Private> *self,
    long long index) {
  return new QVariant::Private(*std::next(self->constBegin(), index));
}

//  QHash<int, QVariant::Private>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QVariant(
    const QHash<int, QVariant::Private> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QVariant::Private>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant::Private *ritual_map_get_QHash_int_QVariant(
    const QHash<int, QVariant::Private> *self,
    int key) {
  return new QVariant::Private(self->value(key));
}

//  QHash<int, QVariant::Private>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QVariant(QHash<int, QVariant::Private> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QList<QVariant>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QVariant>> *ritual_list_make_QList_QVariant() {
  return new QList<QList<QVariant>>();
}

//  void QList<QList<QVariant>>::append(const QList<QVariant> &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QVariant(
    QList<QList<QVariant>> *self,
    const QList<QVariant> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QVariant>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QVariant(
    const QList<QList<QVariant>> *self) {
  return self->size();
}

//  const QList<QVariant> &QList<QList<QVariant>>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_list_at_QList_QVariant(
    const QList<QList<QVariant>> *self,
    long long index) {
  return new QList<QVariant>(self->at(index));
}

//  QList<QList<QVariant>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QVariant(QList<QList<QVariant>> *self) {
  delete self;
}

//  QMultiMap<QString, QVariant>: QMultiMap<QString, QVariant>()
extern "C" Q_DECL_EXPORT
QMultiMap<QString, QVariant> *ritual_map_make_QMultiMap_QString_QVariant() {
  return new QMultiMap<QString, QVariant>();
}

//  QMultiMap<QString, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiMap_QString_QVariant(
    QMultiMap<QString, QVariant> *self,
    const QString *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  QMultiMap<QString, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiMap_QString_QVariant(
    const QMultiMap<QString, QVariant> *self) {
  return self->size();
}

//  QMultiMap<QString, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMultiMap_QString_QVariant(
    const QMultiMap<QString, QVariant> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMultiMap<QString, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QMultiMap_QString_QVariant(
    const QMultiMap<QString, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMultiMap<QString, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiMap_QString_QVariant(
    const QMultiMap<QString, QVariant> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMultiMap<QString, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QMultiMap_QString_QVariant(
    const QMultiMap<QString, QVariant> *self,
    const QString *key) {
  return new QVariant(self->value(*key));
}

//  QMultiMap<QString, QVariant>: ~QMultiMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiMap_QString_QVariant(
    QMultiMap<QString, QVariant> *self) {
  delete self;
}

//  QHash<QByteArray, QVariant>: QHash<QByteArray, QVariant>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QVariant> *ritual_map_make_QHash_QByteArray_QVariant() {
  return new QHash<QByteArray, QVariant>();
}

//  QHash<QByteArray, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_QVariant(
    QHash<QByteArray, QVariant> *self,
    const QByteArray *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  QHash<QByteArray, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_QVariant(
    const QHash<QByteArray, QVariant> *self) {
  return self->size();
}

//  QHash<QByteArray, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_QVariant(
    const QHash<QByteArray, QVariant> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QHash_QByteArray_QVariant(
    const QHash<QByteArray, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QHash<QByteArray, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_QVariant(
    const QHash<QByteArray, QVariant> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QHash_QByteArray_QVariant(
    const QHash<QByteArray, QVariant> *self,
    const QByteArray *key) {
  return new QVariant(self->value(*key));
}

//  QHash<QByteArray, QVariant>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_QVariant(
    QHash<QByteArray, QVariant> *self) {
  delete self;
}

//  QMap<QByteArray, QVariant>: QMap<QByteArray, QVariant>()
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QVariant> *ritual_map_make_QMap_QByteArray_QVariant() {
  return new QMap<QByteArray, QVariant>();
}

//  QMap<QByteArray, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QByteArray_QVariant(
    QMap<QByteArray, QVariant> *self,
    const QByteArray *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  QMap<QByteArray, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QByteArray_QVariant(
    const QMap<QByteArray, QVariant> *self) {
  return self->size();
}

//  QMap<QByteArray, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QMap_QByteArray_QVariant(
    const QMap<QByteArray, QVariant> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QMap<QByteArray, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QMap_QByteArray_QVariant(
    const QMap<QByteArray, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMap<QByteArray, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QByteArray_QVariant(
    const QMap<QByteArray, QVariant> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QMap<QByteArray, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QMap_QByteArray_QVariant(
    const QMap<QByteArray, QVariant> *self,
    const QByteArray *key) {
  return new QVariant(self->value(*key));
}

//  QMap<QByteArray, QVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QByteArray_QVariant(
    QMap<QByteArray, QVariant> *self) {
  delete self;
}

//  QMap<quint16, QVariant>: QMap<quint16, QVariant>()
extern "C" Q_DECL_EXPORT
QMap<quint16, QVariant> *ritual_map_make_QMap_quint16_QVariant() {
  return new QMap<quint16, QVariant>();
}

//  QMap<quint16, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_quint16_QVariant(
    QMap<quint16, QVariant> *self,
    quint16 key,
    const QVariant *value) {
  self->insert(key, *value);
}

//  QMap<quint16, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_quint16_QVariant(
    const QMap<quint16, QVariant> *self) {
  return self->size();
}

//  QMap<quint16, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
quint16 ritual_map_key_QMap_quint16_QVariant(
    const QMap<quint16, QVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<quint16, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QMap_quint16_QVariant(
    const QMap<quint16, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMap<quint16, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_quint16_QVariant(
    const QMap<quint16, QVariant> *self,
    quint16 key) {
  return self->contains(key);
}

//  QMap<quint16, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QMap_quint16_QVariant(
    const QMap<quint16, QVariant> *self,
    quint16 key) {
  return new QVariant(self->value(key));
}

//  QMap<quint16, QVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_quint16_QVariant(QMap<quint16, QVariant> *self) {
  delete self;
}

//  QMap<QUrl, QVariant>: QMap<QUrl, QVariant>()
extern "C" Q_DECL_EXPORT
QMap<QUrl, QVariant> *ritual_map_make_QMap_QUrl_QVariant() {
  return new QMap<QUrl, QVariant>();
}

//  QMap<QUrl, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QUrl_QVariant(
    QMap<QUrl, QVariant> *self,
    const QUrl *key,
    const QVariant *value) {
  self->insert(*key, *value);
}

//  QMap<QUrl, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QUrl_QVariant(
    const QMap<QUrl, QVariant> *self) {
  return self->size();
}

//  QMap<QUrl, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QUrl *ritual_map_key_QMap_QUrl_QVariant(
    const QMap<QUrl, QVariant> *self,
    long long index) {
  return new QUrl(*std::next(self->keyBegin(), index));
}

//  QMap<QUrl, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QMap_QUrl_QVariant(
    const QMap<QUrl, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QMap<QUrl, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QUrl_QVariant(
    const QMap<QUrl, QVariant> *self,
    const QUrl *key) {
  return self->contains(*key);
}

//  QMap<QUrl, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QMap_QUrl_QVariant(
    const QMap<QUrl, QVariant> *self,
    const QUrl *key) {
  return new QVariant(self->value(*key));
}

//  QMap<QUrl, QVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QUrl_QVariant(QMap<QUrl, QVariant> *self) {
  delete self;
}

//  QHash<unsigned int, QVariant>: QHash<unsigned int, QVariant>()
extern "C" Q_DECL_EXPORT
QHash<unsigned int, QVariant> *ritual_map_make_QHash_quint32_QVariant() {
  return new QHash<unsigned int, QVariant>();
}

//  QHash<unsigned int, QVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_quint32_QVariant(
    QHash<unsigned int, QVariant> *self,
    unsigned int key,
    const QVariant *value) {
  self->insert(key, *value);
}

//  QHash<unsigned int, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_quint32_QVariant(
    const QHash<unsigned int, QVariant> *self) {
  return self->size();
}

//  QHash<unsigned int, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
unsigned int ritual_map_key_QHash_quint32_QVariant(
    const QHash<unsigned int, QVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<unsigned int, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QHash_quint32_QVariant(
    const QHash<unsigned int, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QHash<unsigned int, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_quint32_QVariant(
    const QHash<unsigned int, QVariant> *self,
    unsigned int key) {
  return self->contains(key);
}

//  QHash<unsigned int, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QHash_quint32_QVariant(
    const QHash<unsigned int, QVariant> *self,
    unsigned int key) {
  return new QVariant(self->value(key));
}

//  QHash<unsigned int, QVariant>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_quint32_QVariant(
    QHash<unsigned int, QVariant> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QVariant, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVariant() {
  return new QMetaType(QMetaType::fromType<QVariant>());
}

//  the QMetaType of QList<QVariant>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QVariant() {
  return new QMetaType(QMetaType::fromType<QList<QVariant>>());
}

//  the QMetaSequence of QList<QVariant>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QVariant() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QVariant>>());
}

//  the QMetaType of QList<QList<QVariant>>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QVariant() {
  return new QMetaType(QMetaType::fromType<QList<QList<QVariant>>>());
}

//  the QMetaSequence of QList<QList<QVariant>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QVariant() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QVariant>>>());
}

//  the QMetaType of QHash<int, QVariant>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<int, QVariant>>());
}

//  the QMetaAssociation of QHash<int, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QVariant>>());
}

//  the QMetaType of QHash<QString, QVariant>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QVariant>>());
}

//  the QMetaAssociation of QHash<QString, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QVariant>>());
}

//  the QMetaType of QMap<QString, QVariant>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QVariant() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QVariant>>());
}

//  the QMetaAssociation of QMap<QString, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QVariant>>());
}

//  the QMetaType of QMultiMap<QString, QVariant>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiMap_QString_QVariant() {
  return new QMetaType(QMetaType::fromType<QMultiMap<QString, QVariant>>());
}

//  the QMetaAssociation of QMultiMap<QString, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiMap_QString_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiMap<QString, QVariant>>());
}

//  the QMetaType of QHash<QByteArray, QVariant>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, QVariant>>());
}

//  the QMetaAssociation of QHash<QByteArray, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, QVariant>>());
}

//  the QMetaType of QMap<int, QVariant>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QVariant() {
  return new QMetaType(QMetaType::fromType<QMap<int, QVariant>>());
}

//  the QMetaAssociation of QMap<int, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QVariant>>());
}

//  the QMetaType of QMap<QByteArray, QVariant>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QByteArray_QVariant() {
  return new QMetaType(QMetaType::fromType<QMap<QByteArray, QVariant>>());
}

//  the QMetaAssociation of QMap<QByteArray, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QByteArray_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QByteArray, QVariant>>());
}

//  the QMetaType of QMap<quint16, QVariant>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_quint16_QVariant() {
  return new QMetaType(QMetaType::fromType<QMap<quint16, QVariant>>());
}

//  the QMetaAssociation of QMap<quint16, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_quint16_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<quint16, QVariant>>());
}

//  the QMetaType of QMap<QUrl, QVariant>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QUrl_QVariant() {
  return new QMetaType(QMetaType::fromType<QMap<QUrl, QVariant>>());
}

//  the QMetaAssociation of QMap<QUrl, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QUrl_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QUrl, QVariant>>());
}

//  the QMetaType of QHash<unsigned int, QVariant>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_quint32_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<unsigned int, QVariant>>());
}

//  the QMetaAssociation of QHash<unsigned int, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_quint32_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<unsigned int, QVariant>>());
}
