//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttpheaders.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_http_headers_int_list, ritual_cute_http_headers_date_count,
//  ritual_cute_http_headers_date_at, ritual_cute_http_headers_to_pairs and
//  ritual_cute_http_headers_from_pairs, written by hand on 2026-12-06 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#include <optional>
#include <QtCore/QAnyStringView>
#include <QtCore/QList>
#include <QtCore/QDateTime>
#include <QtNetwork/QHttpHeaderRangeSet>
#include <utility>
#include <QtCore/QByteArray>
#include <QtCore/QMultiMap>
#include <QtCore/QMultiHash>

//  QHttpHeaders::QHttpHeaders()
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeadersC1Ev() {
  return new QHttpHeaders();
}

//  QHttpHeaders::~QHttpHeaders()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeadersD1Ev(QHttpHeaders *self) {
  delete self;
}

//  QHttpHeaders::QHttpHeaders(const QHttpHeaders &other)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeadersC1ERKS_(const QHttpHeaders *other) {
  return new QHttpHeaders(*other);
}

//  QHttpHeaders::QHttpHeaders(QHttpHeaders &&other)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeadersC1EOS_(QHttpHeaders *other) {
  return new QHttpHeaders(std::move(*other));
}

//  QHttpHeaders &QHttpHeaders::operator=(const QHttpHeaders &other)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeadersaSERKS_(
    QHttpHeaders *self,
    const QHttpHeaders *other) {
  return &(self->operator=(*other));
}

//  QHttpHeaders &QHttpHeaders::operator=(QHttpHeaders &&other)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeadersaSEOS_(
    QHttpHeaders *self,
    QHttpHeaders *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QHttpHeaders::swap(QHttpHeaders &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders4swapERS_(
    QHttpHeaders *self,
    QHttpHeaders *other) {
  self->swap(*other);
}

//  bool QHttpHeaders::append(QAnyStringView name, QAnyStringView value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders6appendE14QAnyStringViewS0_(
    QHttpHeaders *self,
    const QString *name,
    const QString *value) {
  return self->append(QAnyStringView(*name), QAnyStringView(*value));
}

//  bool QHttpHeaders::append(WellKnownHeader name, QAnyStringView value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders6appendENS_15WellKnownHeaderE14QAnyStringView(
    QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name,
    const QString *value) {
  return self->append(name, QAnyStringView(*value));
}

//  bool QHttpHeaders::insert(qsizetype i, QAnyStringView name,
//      QAnyStringView value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders6insertEx14QAnyStringViewS0_(
    QHttpHeaders *self,
    qsizetype i,
    const QString *name,
    const QString *value) {
  return self->insert(i, QAnyStringView(*name), QAnyStringView(*value));
}

//  bool QHttpHeaders::insert(qsizetype i, WellKnownHeader name,
//      QAnyStringView value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders6insertExNS_15WellKnownHeaderE14QAnyStringView(
    QHttpHeaders *self,
    qsizetype i,
    QHttpHeaders::WellKnownHeader name,
    const QString *value) {
  return self->insert(i, name, QAnyStringView(*value));
}

//  bool QHttpHeaders::replace(qsizetype i, QAnyStringView name,
//      QAnyStringView newValue)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders7replaceEx14QAnyStringViewS0_(
    QHttpHeaders *self,
    qsizetype i,
    const QString *name,
    const QString *newValue) {
  return self->replace(i, QAnyStringView(*name), QAnyStringView(*newValue));
}

//  bool QHttpHeaders::replace(qsizetype i, WellKnownHeader name,
//      QAnyStringView newValue)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders7replaceExNS_15WellKnownHeaderE14QAnyStringView(
    QHttpHeaders *self,
    qsizetype i,
    QHttpHeaders::WellKnownHeader name,
    const QString *newValue) {
  return self->replace(i, name, QAnyStringView(*newValue));
}

//  bool QHttpHeaders::replaceOrAppend(QAnyStringView name, QAnyStringView
//      newValue)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders15replaceOrAppendE14QAnyStringViewS0_(
    QHttpHeaders *self,
    const QString *name,
    const QString *newValue) {
  return self->replaceOrAppend(
      QAnyStringView(*name),
      QAnyStringView(*newValue));
}

//  bool QHttpHeaders::replaceOrAppend(WellKnownHeader name, QAnyStringView
//      newValue)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttpHeaders15replaceOrAppendENS_15WellKnownHeaderE14QAnyStringView(
    QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name,
    const QString *newValue) {
  return self->replaceOrAppend(name, QAnyStringView(*newValue));
}

//  bool QHttpHeaders::contains(QAnyStringView name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttpHeaders8containsE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  return self->contains(QAnyStringView(*name));
}

//  bool QHttpHeaders::contains(WellKnownHeader name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttpHeaders8containsENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  return self->contains(name);
}

//  void QHttpHeaders::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders5clearEv(QHttpHeaders *self) {
  self->clear();
}

//  void QHttpHeaders::removeAll(QAnyStringView name)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders9removeAllE14QAnyStringView(
    QHttpHeaders *self,
    const QString *name) {
  self->removeAll(QAnyStringView(*name));
}

//  void QHttpHeaders::removeAll(WellKnownHeader name)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders9removeAllENS_15WellKnownHeaderE(
    QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  self->removeAll(name);
}

//  void QHttpHeaders::removeAt(qsizetype i)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders8removeAtEx(QHttpHeaders *self, qsizetype i) {
  self->removeAt(i);
}

//  QByteArrayView QHttpHeaders::value(QAnyStringView name, QByteArrayView
//      defaultValue) const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK12QHttpHeaders5valueE14QAnyStringView14QByteArrayView(
    const QHttpHeaders *self,
    const QString *name,
    const QByteArrayView *defaultValue) {
  return new QByteArrayView(
      self->value(
          QAnyStringView(*name),
          *defaultValue));
}

//  QByteArrayView QHttpHeaders::value(WellKnownHeader name, QByteArrayView
//      defaultValue) const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK12QHttpHeaders5valueENS_15WellKnownHeaderE14QByteArrayView(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name,
    const QByteArrayView *defaultValue) {
  return new QByteArrayView(self->value(name, *defaultValue));
}

//  QList<QByteArray> QHttpHeaders::values(QAnyStringView name) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK12QHttpHeaders6valuesE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  return new QList<QByteArray>(self->values(QAnyStringView(*name)));
}

//  QList<QByteArray> QHttpHeaders::values(WellKnownHeader name) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK12QHttpHeaders6valuesENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  return new QList<QByteArray>(self->values(name));
}

//  QByteArrayView QHttpHeaders::valueAt(qsizetype i) const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK12QHttpHeaders7valueAtEx(
    const QHttpHeaders *self,
    qsizetype i) {
  return new QByteArrayView(self->valueAt(i));
}

//  QLatin1StringView QHttpHeaders::nameAt(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK12QHttpHeaders6nameAtEx(
    const QHttpHeaders *self,
    qsizetype i) {
  return new QLatin1String(self->nameAt(i));
}

//  QByteArray QHttpHeaders::combinedValue(QAnyStringView name) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QHttpHeaders13combinedValueE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  return new QByteArray(self->combinedValue(QAnyStringView(*name)));
}

//  QByteArray QHttpHeaders::combinedValue(WellKnownHeader name) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QHttpHeaders13combinedValueENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  return new QByteArray(self->combinedValue(name));
}

//  std::optional<qint64> QHttpHeaders::intValue(QAnyStringView name) const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK12QHttpHeaders8intValueE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  static thread_local long long held;
  return [](const std::optional<qint64> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->intValue(
          QAnyStringView(*name)));
}

//  std::optional<qint64> QHttpHeaders::intValue(WellKnownHeader name) const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK12QHttpHeaders8intValueENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  static thread_local long long held;
  return [](const std::optional<qint64> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->intValue(
          name));
}

//  std::optional<QList<qint64>> QHttpHeaders::intValues(QAnyStringView name)
//      const
extern "C" Q_DECL_EXPORT
std::optional<QList<qint64>> *ritual_ZNK12QHttpHeaders9intValuesE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  return new std::optional<QList<qint64>>(
      self->intValues(
          QAnyStringView(*name)));
}

//  std::optional<QList<qint64>> QHttpHeaders::intValues(WellKnownHeader
//      name) const
extern "C" Q_DECL_EXPORT
std::optional<QList<qint64>> *ritual_ZNK12QHttpHeaders9intValuesENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  return new std::optional<QList<qint64>>(self->intValues(name));
}

//  std::optional<qint64> QHttpHeaders::intValueAt(qsizetype i) const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK12QHttpHeaders10intValueAtEx(
    const QHttpHeaders *self,
    qsizetype i) {
  static thread_local long long held;
  return [](const std::optional<qint64> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->intValueAt(
          i));
}

//  std::optional<QDateTime> QHttpHeaders::dateTimeValue(QAnyStringView name)
//      const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK12QHttpHeaders13dateTimeValueE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  return [](std::optional<QDateTime> given) -> QDateTime * {
    return given ? new QDateTime(std::move(*given)) : nullptr;
  }(
      self->dateTimeValue(
          QAnyStringView(*name)));
}

//  std::optional<QDateTime> QHttpHeaders::dateTimeValue(WellKnownHeader
//      name) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK12QHttpHeaders13dateTimeValueENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  return [](std::optional<QDateTime> given) -> QDateTime * {
    return given ? new QDateTime(std::move(*given)) : nullptr;
  }(
      self->dateTimeValue(
          name));
}

//  std::optional<QList<QDateTime>>
//      QHttpHeaders::dateTimeValues(QAnyStringView name) const
extern "C" Q_DECL_EXPORT
std::optional<QList<QDateTime>> *ritual_ZNK12QHttpHeaders14dateTimeValuesE14QAnyStringView(
    const QHttpHeaders *self,
    const QString *name) {
  return new std::optional<QList<QDateTime>>(
      self->dateTimeValues(
          QAnyStringView(*name)));
}

//  std::optional<QList<QDateTime>>
//      QHttpHeaders::dateTimeValues(WellKnownHeader name) const
extern "C" Q_DECL_EXPORT
std::optional<QList<QDateTime>> *ritual_ZNK12QHttpHeaders14dateTimeValuesENS_15WellKnownHeaderE(
    const QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name) {
  return new std::optional<QList<QDateTime>>(self->dateTimeValues(name));
}

//  std::optional<QDateTime> QHttpHeaders::dateTimeValueAt(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK12QHttpHeaders15dateTimeValueAtEx(
    const QHttpHeaders *self,
    qsizetype i) {
  return [](std::optional<QDateTime> given) -> QDateTime * {
    return given ? new QDateTime(std::move(*given)) : nullptr;
  }(
      self->dateTimeValueAt(
          i));
}

//  void QHttpHeaders::setDateTimeValue(QAnyStringView name, const QDateTime
//      &dateTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders16setDateTimeValueE14QAnyStringViewRK9QDateTime(
    QHttpHeaders *self,
    const QString *name,
    const QDateTime *dateTime) {
  self->setDateTimeValue(QAnyStringView(*name), *dateTime);
}

//  void QHttpHeaders::setDateTimeValue(WellKnownHeader name, const QDateTime
//      &dateTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders16setDateTimeValueENS_15WellKnownHeaderERK9QDateTime(
    QHttpHeaders *self,
    QHttpHeaders::WellKnownHeader name,
    const QDateTime *dateTime) {
  self->setDateTimeValue(name, *dateTime);
}

//  std::optional<QHttpHeaderRangeSet> QHttpHeaders::rangeValues() const
extern "C" Q_DECL_EXPORT
QHttpHeaderRangeSet *ritual_ZNK12QHttpHeaders11rangeValuesEv(
    const QHttpHeaders *self) {
  return [](std::optional<QHttpHeaderRangeSet> given) -> QHttpHeaderRangeSet * {
    return given ? new QHttpHeaderRangeSet(std::move(*given)) : nullptr;
  }(
      self->rangeValues());
}

//  void QHttpHeaders::setRangeValues(const QHttpHeaderRangeSet &ranges)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders14setRangeValuesERK19QHttpHeaderRangeSet(
    QHttpHeaders *self,
    const QHttpHeaderRangeSet *ranges) {
  self->setRangeValues(*ranges);
}

//  qsizetype QHttpHeaders::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QHttpHeaders4sizeEv(const QHttpHeaders *self) {
  return self->size();
}

//  void QHttpHeaders::reserve(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttpHeaders7reserveEx(QHttpHeaders *self, qsizetype size) {
  self->reserve(size);
}

//  bool QHttpHeaders::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttpHeaders7isEmptyEv(const QHttpHeaders *self) {
  return self->isEmpty();
}

//  QByteArrayView QHttpHeaders::wellKnownHeaderName(WellKnownHeader name)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN12QHttpHeaders19wellKnownHeaderNameENS_15WellKnownHeaderE(
    QHttpHeaders::WellKnownHeader name) {
  return new QByteArrayView(QHttpHeaders::wellKnownHeaderName(name));
}

//  QHttpHeaders QHttpHeaders::fromListOfPairs(const
//      QList<std::pair<QByteArray, QByteArray>> &headers)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeaders15fromListOfPairsERK5QListISt4pairI10QByteArrayS2_EE(
    const QList<std::pair<QByteArray, QByteArray>> *headers) {
  return new QHttpHeaders(QHttpHeaders::fromListOfPairs(*headers));
}

//  QHttpHeaders QHttpHeaders::fromMultiMap(const QMultiMap<QByteArray,
//      QByteArray> &headers)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeaders12fromMultiMapERK9QMultiMapI10QByteArrayS1_E(
    const QMultiMap<QByteArray, QByteArray> *headers) {
  return new QHttpHeaders(QHttpHeaders::fromMultiMap(*headers));
}

//  QHttpHeaders QHttpHeaders::fromMultiHash(const QMultiHash<QByteArray,
//      QByteArray> &headers)
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZN12QHttpHeaders13fromMultiHashERK10QMultiHashI10QByteArrayS1_E(
    const QMultiHash<QByteArray, QByteArray> *headers) {
  return new QHttpHeaders(QHttpHeaders::fromMultiHash(*headers));
}

//  QList<std::pair<QByteArray, QByteArray>> QHttpHeaders::toListOfPairs()
//      const
extern "C" Q_DECL_EXPORT
QList<std::pair<QByteArray, QByteArray>> *ritual_ZNK12QHttpHeaders13toListOfPairsEv(
    const QHttpHeaders *self) {
  return new QList<std::pair<QByteArray, QByteArray>>(self->toListOfPairs());
}

//  QMultiMap<QByteArray, QByteArray> QHttpHeaders::toMultiMap() const
extern "C" Q_DECL_EXPORT
QMultiMap<QByteArray, QByteArray> *ritual_ZNK12QHttpHeaders10toMultiMapEv(
    const QHttpHeaders *self) {
  return new QMultiMap<QByteArray, QByteArray>(self->toMultiMap());
}

//  QMultiHash<QByteArray, QByteArray> QHttpHeaders::toMultiHash() const
extern "C" Q_DECL_EXPORT
QMultiHash<QByteArray, QByteArray> *ritual_ZNK12QHttpHeaders11toMultiHashEv(
    const QHttpHeaders *self) {
  return new QMultiHash<QByteArray, QByteArray>(self->toMultiHash());
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QHttpHeaders &headers)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK12QHttpHeaders(
    const QDebug *debug,
    const QHttpHeaders *headers) {
  return new QDebug(operator<<(*debug, *headers));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QHttpHeaders &headers)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK12QHttpHeaders(
    QDataStream *stream,
    const QHttpHeaders *headers) {
  return &(operator<<(*stream, *headers));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QHttpHeaders &headers)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR12QHttpHeaders(
    QDataStream *stream,
    QHttpHeaders *headers) {
  return &(operator>>(*stream, *headers));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  void QHttpHeaders::verify(qsizetype pos, qsizetype n) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QHttpHeaders6verifyExx(
    const QHttpHeaders *self,
    qsizetype pos,
    qsizetype n) {
  self->verify(pos, n);
}

//  a std::optional<qint64> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__std_optional_qint64(
    std::optional<qint64> *self) {
  delete self;
}

//  a std::optional<QList<qint64>> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__std_optional_QList_qint64(
    std::optional<QList<qint64>> *self) {
  delete self;
}

//  a std::optional<QDateTime> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__std_optional_QDateTime(
    std::optional<QDateTime> *self) {
  delete self;
}

//  a std::optional<QList<QDateTime>> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__std_optional_QList_QDateTime(
    std::optional<QList<QDateTime>> *self) {
  delete self;
}

//  a std::optional<QHttpHeaderRangeSet> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__std_optional_QHttpHeaderRangeSet(
    std::optional<QHttpHeaderRangeSet> *self) {
  delete self;
}

//  a QList<std::pair<QByteArray, QByteArray>> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__QList_std_pair_QByteArray_QByteArray(
    QList<std::pair<QByteArray, QByteArray>> *self) {
  delete self;
}

//  a QMultiMap<QByteArray, QByteArray> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__QMultiMap_QByteArray_QByteArray(
    QMultiMap<QByteArray, QByteArray> *self) {
  delete self;
}

//  a QMultiHash<QByteArray, QByteArray> a ritual of QHttpHeaders gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttpHeaders__QMultiHash_QByteArray_QByteArray(
    QMultiHash<QByteArray, QByteArray> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<QHttpHeaders::WellKnownHeader>::QList()
extern "C" Q_DECL_EXPORT
QList<QHttpHeaders::WellKnownHeader> *ritual_list_make_QHttpHeaders__WellKnownHeader() {
  return new QList<QHttpHeaders::WellKnownHeader>();
}

//  void QList<QHttpHeaders::WellKnownHeader>::append(const
//      QHttpHeaders::WellKnownHeader &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHttpHeaders__WellKnownHeader(
    QList<QHttpHeaders::WellKnownHeader> *self,
    QHttpHeaders::WellKnownHeader element) {
  self->append(element);
}

//  qsizetype QList<QHttpHeaders::WellKnownHeader>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHttpHeaders__WellKnownHeader(
    const QList<QHttpHeaders::WellKnownHeader> *self) {
  return self->size();
}

//  const QHttpHeaders::WellKnownHeader
//      &QList<QHttpHeaders::WellKnownHeader>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHttpHeaders::WellKnownHeader ritual_list_at_QHttpHeaders__WellKnownHeader(
    const QList<QHttpHeaders::WellKnownHeader> *self,
    long long index) {
  return self->at(index);
}

//  QList<QHttpHeaders::WellKnownHeader>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHttpHeaders__WellKnownHeader(
    QList<QHttpHeaders::WellKnownHeader> *self) {
  delete self;
}

//  std::optional<QList<qint64>> QHttpHeaders::intValues(...) const,
//  written by hand on 2026-12-06, for QHttpHeaders.intValues: the list the
//  std::optional a ritual of 'intValues' gave holds, as a new QList<qint64>
//  Python owns as a cute QList['qint64'], or no address where it holds
//  none. Python removes the std::optional after, by its own ritual.
extern "C" Q_DECL_EXPORT
QList<qint64> *ritual_cute_http_headers_int_list(
    const std::optional<QList<qint64>> *given) {
  return given->has_value() ? new QList<qint64>(**given) : nullptr;
}

//  std::optional<QList<QDateTime>> QHttpHeaders::dateTimeValues(...)
//  const, written by hand on 2026-12-06, for QHttpHeaders.dateTimeValues:
//  the number of dates the std::optional a ritual of 'dateTimeValues' gave
//  holds, or -1 where it holds no list. A QList<QDateTime> has no cute
//  class, so Python copies each date with the ritual below and removes the
//  std::optional after, by its own ritual.
extern "C" Q_DECL_EXPORT
long long ritual_cute_http_headers_date_count(
    const std::optional<QList<QDateTime>> *given) {
  return given->has_value() ? static_cast<long long>((*given)->size()) : -1;
}

//  std::optional<QList<QDateTime>> QHttpHeaders::dateTimeValues(...)
//  const, written by hand on 2026-12-06, for QHttpHeaders.dateTimeValues:
//  a copy of the date at 'index' of the list the std::optional holds, a new
//  QDateTime Python owns. Python asks only for a place below the number
//  the ritual above gave.
extern "C" Q_DECL_EXPORT
QDateTime *ritual_cute_http_headers_date_at(
    const std::optional<QList<QDateTime>> *given,
    long long index) {
  return new QDateTime((*given)->at(static_cast<qsizetype>(index)));
}

//  QList<std::pair<QByteArray, QByteArray>> QHttpHeaders::toListOfPairs()
//  const, written by hand on 2026-12-06, for QHttpHeaders.toListOfPairs:
//  Qt's pairs as one QList<QByteArray>, each name followed by its value,
//  as a list of std::pair has no cute class and a QByteArrayList has.
//  Python reads it as a cute QByteArrayList, pairs the arrays up again,
//  and removes it.
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_cute_http_headers_to_pairs(
    const QHttpHeaders *self) {
  const QList<std::pair<QByteArray, QByteArray>> pairs =
      self->toListOfPairs();
  QList<QByteArray> *flat = new QList<QByteArray>();
  flat->reserve(pairs.size() * 2);
  for (const std::pair<QByteArray, QByteArray> &pair : pairs) {
    flat->append(pair.first);
    flat->append(pair.second);
  }
  return flat;
}

//  QHttpHeaders QHttpHeaders::fromListOfPairs(const
//  QList<std::pair<QByteArray, QByteArray>> &headers), written by hand on
//  2026-12-06, for QHttpHeaders.fromListOfPairs: the pairs handed over as
//  one QList<QByteArray>, each name followed by its value, made into Qt's
//  list of pairs here. Python makes the QByteArrayList of the pairs it was
//  given, and hands over only an even number of arrays; a last one alone
//  would be left out.
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_cute_http_headers_from_pairs(
    const QList<QByteArray> *flat) {
  QList<std::pair<QByteArray, QByteArray>> pairs;
  pairs.reserve(flat->size() / 2);
  for (qsizetype index = 0; index + 1 < flat->size(); index += 2)
    pairs.append(std::pair<QByteArray, QByteArray>(
        flat->at(index), flat->at(index + 1)));
  return new QHttpHeaders(QHttpHeaders::fromListOfPairs(pairs));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpHeaders, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpHeaders() {
  return new QMetaType(QMetaType::fromType<QHttpHeaders>());
}

//  the meta-object moc wrote for QHttpHeaders, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHttpHeaders() {
  return &QHttpHeaders::staticMetaObject;
}

//  the QMetaType of QList<QHttpHeaders::WellKnownHeader>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHttpHeaders__WellKnownHeader() {
  return new QMetaType(QMetaType::fromType<QList<QHttpHeaders::WellKnownHeader>>());
}

//  the QMetaSequence of QList<QHttpHeaders::WellKnownHeader>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHttpHeaders__WellKnownHeader() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHttpHeaders::WellKnownHeader>>());
}
