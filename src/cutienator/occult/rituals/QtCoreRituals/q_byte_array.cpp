//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbytearray.h, Qt 6.12.0. Changes made here are lost. Edited by
//  hand on 2026-12-06, at the end of the file:
//  ritual_cute_byte_array_remove_if, for QByteArray.removeIf (on Qt's
//  public 'erase_if' since 2026-12-08), and
//  ritual_cute_byte_array_std_string_make, _data and _size, for
//  QByteArray.fromStdString and QByteArray.toStdString. Edited by hand on
//  2026-12-12, after those: ritual_cute_byte_array_reverse_iterator_at,
//  _minus, _equal, _step and _plus, for QByteArray.const_reverse_iterator.
//  Edited by hand on 2026-12-22, at the end: ritual_cute_byte_array_list_join
//  and _join_size, for QByteArrayList.join.
#include <QtCore/qset.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qchar.h>
#include <QtCore/qlist.h>
#include <QtCore/qbytearraylist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <string_view>
#include <QtCore/QByteArray>
#include <string>

//  QByteArray::QByteArray()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1Ev() {
  return new QByteArray();
}

//  QByteArray::QByteArray(const char *a0, qsizetype size)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1EPKcx(const char *a0, qsizetype size) {
  return new QByteArray(a0, size);
}

//  QByteArray::QByteArray(qsizetype size, char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1Exc(qsizetype size, char c) {
  return new QByteArray(size, c);
}

//  QByteArray::QByteArray(qsizetype size, Qt::Initialization a1)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1ExN2Qt14InitializationE(
    qsizetype size,
    Qt::Initialization a1) {
  return new QByteArray(size, a1);
}

//  QByteArray::QByteArray(QByteArrayView v)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1E14QByteArrayView(
    const QByteArrayView *v) {
  return new QByteArray(*v);
}

//  QByteArray::QByteArray(const QByteArray &a0)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1ERKS_(const QByteArray *a0) {
  return new QByteArray(*a0);
}

//  QByteArray::~QByteArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArrayD1Ev(QByteArray *self) {
  delete self;
}

//  QByteArray &QByteArray::operator=(const QByteArray &a0)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayaSERKS_(
    QByteArray *self,
    const QByteArray *a0) {
  return &(self->operator=(*a0));
}

//  QByteArray &QByteArray::operator=(const char *str)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayaSEPKc(QByteArray *self, const char *str) {
  return &(self->operator=(str));
}

//  QByteArray::QByteArray(QByteArray &&other)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1EOS_(QByteArray *other) {
  return new QByteArray(std::move(*other));
}

//  QByteArray &QByteArray::operator=(QByteArray &&other)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayaSEOS_(
    QByteArray *self,
    QByteArray *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QByteArray::swap(QByteArray &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray4swapERS_(QByteArray *self, QByteArray *other) {
  self->swap(*other);
}

//  bool QByteArray::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray7isEmptyEv(const QByteArray *self) {
  return self->isEmpty();
}

//  void QByteArray::resize(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray6resizeEx(QByteArray *self, qsizetype size) {
  self->resize(size);
}

//  void QByteArray::resize(qsizetype size, char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray6resizeExc(
    QByteArray *self,
    qsizetype size,
    char c) {
  self->resize(size, c);
}

//  void QByteArray::resizeForOverwrite(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray18resizeForOverwriteEx(
    QByteArray *self,
    qsizetype size) {
  self->resizeForOverwrite(size);
}

//  QByteArray &QByteArray::fill(char c, qsizetype size)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray4fillEcx(
    QByteArray *self,
    char c,
    qsizetype size) {
  return &(self->fill(c, size));
}

//  qsizetype QByteArray::capacity() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray8capacityEv(const QByteArray *self) {
  return self->capacity();
}

//  void QByteArray::reserve(qsizetype size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray7reserveEx(QByteArray *self, qsizetype size) {
  self->reserve(size);
}

//  void QByteArray::squeeze()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray7squeezeEv(QByteArray *self) {
  self->squeeze();
}

#if !defined(QT_NO_CAST_FROM_BYTEARRAY)
//  const char *QByteArray::operator const char *() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK10QByteArraycvPKcEv(const QByteArray *self) {
  return self->operator const char *();
}
#endif  // !defined(QT_NO_CAST_FROM_BYTEARRAY)

#if !defined(QT_NO_CAST_FROM_BYTEARRAY)
//  const void *QByteArray::operator const void *() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK10QByteArraycvPKvEv(const QByteArray *self) {
  return self->operator const void *();
}
#endif  // !defined(QT_NO_CAST_FROM_BYTEARRAY)

#if (!defined(Q_OS_QNX) || !defined(Q_CC_GNU_ONLY) || Q_CC_GNU_ONLY > \
    803) && (!defined(Q_CC_GHS) || !defined(__GHS_VERSION_NUMBER) || \
    __GHS_VERSION_NUMBER > 202214)
//  std::string_view QByteArray::operator basic_string_view() const
extern "C" Q_DECL_EXPORT
std::string_view *ritual_ZNK10QByteArraycvSt17basic_string_viewIcSt11char_traitsIcEEEv(
    const QByteArray *self) {
  return new std::string_view(self->operator std::string_view());
}
#endif

//  char *QByteArray::data()
extern "C" Q_DECL_EXPORT
char *ritual_ZN10QByteArray4dataEv(QByteArray *self) {
  return self->data();
}

//  const char *QByteArray::data() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK10QByteArray4dataEv(const QByteArray *self) {
  return self->data();
}

//  const char *QByteArray::constData() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK10QByteArray9constDataEv(const QByteArray *self) {
  return self->constData();
}

//  void QByteArray::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray6detachEv(QByteArray *self) {
  self->detach();
}

//  bool QByteArray::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray10isDetachedEv(const QByteArray *self) {
  return self->isDetached();
}

//  bool QByteArray::isSharedWith(const QByteArray &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray12isSharedWithERKS_(
    const QByteArray *self,
    const QByteArray *other) {
  return self->isSharedWith(*other);
}

//  void QByteArray::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray5clearEv(QByteArray *self) {
  self->clear();
}

//  char QByteArray::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
char ritual_ZNK10QByteArray2atEx(const QByteArray *self, qsizetype i) {
  return self->at(i);
}

//  char QByteArray::operator[](qsizetype i) const
extern "C" Q_DECL_EXPORT
char ritual_ZNK10QByteArrayixEx(const QByteArray *self, qsizetype i) {
  return self->operator[](i);
}

//  char &QByteArray::operator[](qsizetype i)
extern "C" Q_DECL_EXPORT
char *ritual_ZN10QByteArrayixEx(QByteArray *self, qsizetype i) {
  return &(self->operator[](i));
}

//  char QByteArray::front() const
extern "C" Q_DECL_EXPORT
char ritual_ZNK10QByteArray5frontEv(const QByteArray *self) {
  return self->front();
}

//  char &QByteArray::front()
extern "C" Q_DECL_EXPORT
char *ritual_ZN10QByteArray5frontEv(QByteArray *self) {
  return &(self->front());
}

//  char QByteArray::back() const
extern "C" Q_DECL_EXPORT
char ritual_ZNK10QByteArray4backEv(const QByteArray *self) {
  return self->back();
}

//  char &QByteArray::back()
extern "C" Q_DECL_EXPORT
char *ritual_ZN10QByteArray4backEv(QByteArray *self) {
  return &(self->back());
}

//  qsizetype QByteArray::indexOf(char c, qsizetype from) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray7indexOfEcx(
    const QByteArray *self,
    char c,
    qsizetype from) {
  return self->indexOf(c, from);
}

//  qsizetype QByteArray::indexOf(QByteArrayView bv, qsizetype from) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray7indexOfE14QByteArrayViewx(
    const QByteArray *self,
    const QByteArrayView *bv,
    qsizetype from) {
  return self->indexOf(*bv, from);
}

//  qsizetype QByteArray::lastIndexOf(char c, qsizetype from) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray11lastIndexOfEcx(
    const QByteArray *self,
    char c,
    qsizetype from) {
  return self->lastIndexOf(c, from);
}

//  qsizetype QByteArray::lastIndexOf(QByteArrayView bv) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray11lastIndexOfE14QByteArrayView(
    const QByteArray *self,
    const QByteArrayView *bv) {
  return self->lastIndexOf(*bv);
}

//  qsizetype QByteArray::lastIndexOf(QByteArrayView bv, qsizetype from)
//      const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray11lastIndexOfE14QByteArrayViewx(
    const QByteArray *self,
    const QByteArrayView *bv,
    qsizetype from) {
  return self->lastIndexOf(*bv, from);
}

//  bool QByteArray::contains(char c) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray8containsEc(const QByteArray *self, char c) {
  return self->contains(c);
}

//  bool QByteArray::contains(QByteArrayView bv) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray8containsE14QByteArrayView(
    const QByteArray *self,
    const QByteArrayView *bv) {
  return self->contains(*bv);
}

//  qsizetype QByteArray::count(char c) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray5countEc(const QByteArray *self, char c) {
  return self->count(c);
}

//  qsizetype QByteArray::count(QByteArrayView bv) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray5countE14QByteArrayView(
    const QByteArray *self,
    const QByteArrayView *bv) {
  return self->count(*bv);
}

//  int QByteArray::compare(QByteArrayView a) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QByteArray7compareE14QByteArrayView(
    const QByteArray *self,
    const QByteArrayView *a) {
  return self->compare(*a);
}

//  int QByteArray::compare(QByteArrayView a, Qt::CaseSensitivity cs) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QByteArray7compareE14QByteArrayViewN2Qt15CaseSensitivityE(
    const QByteArray *self,
    const QByteArrayView *a,
    Qt::CaseSensitivity cs) {
  return self->compare(*a, cs);
}

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::left(qsizetype n) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray4leftEx(
    const QByteArray *self,
    qsizetype n) {
  return new QByteArray(self->left(n));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::right(qsizetype n) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray5rightEx(
    const QByteArray *self,
    qsizetype n) {
  return new QByteArray(self->right(n));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::mid(qsizetype index, qsizetype len) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray3midExx(
    const QByteArray *self,
    qsizetype index,
    qsizetype len) {
  return new QByteArray(self->mid(index, len));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::first(qsizetype n) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray5firstEx(
    const QByteArray *self,
    qsizetype n) {
  return new QByteArray(self->first(n));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::last(qsizetype n) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray4lastEx(
    const QByteArray *self,
    qsizetype n) {
  return new QByteArray(self->last(n));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::sliced(qsizetype pos) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray6slicedEx(
    const QByteArray *self,
    qsizetype pos) {
  return new QByteArray(self->sliced(pos));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::sliced(qsizetype pos, qsizetype n) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray6slicedExx(
    const QByteArray *self,
    qsizetype pos,
    qsizetype n) {
  return new QByteArray(self->sliced(pos, n));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

#if !(QT_CORE_REMOVED_SINCE(6, 7))
//  QByteArray QByteArray::chopped(qsizetype len) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray7choppedEx(
    const QByteArray *self,
    qsizetype len) {
  return new QByteArray(self->chopped(len));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 7))

//  bool QByteArray::startsWith(QByteArrayView bv) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray10startsWithE14QByteArrayView(
    const QByteArray *self,
    const QByteArrayView *bv) {
  return self->startsWith(*bv);
}

//  bool QByteArray::startsWith(char c) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray10startsWithEc(const QByteArray *self, char c) {
  return self->startsWith(c);
}

//  bool QByteArray::endsWith(char c) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray8endsWithEc(const QByteArray *self, char c) {
  return self->endsWith(c);
}

//  bool QByteArray::endsWith(QByteArrayView bv) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray8endsWithE14QByteArrayView(
    const QByteArray *self,
    const QByteArrayView *bv) {
  return self->endsWith(*bv);
}

//  bool QByteArray::isUpper() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray7isUpperEv(const QByteArray *self) {
  return self->isUpper();
}

//  bool QByteArray::isLower() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray7isLowerEv(const QByteArray *self) {
  return self->isLower();
}

//  bool QByteArray::isValidUtf8() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray11isValidUtf8Ev(const QByteArray *self) {
  return self->isValidUtf8();
}

//  void QByteArray::truncate(qsizetype pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray8truncateEx(QByteArray *self, qsizetype pos) {
  self->truncate(pos);
}

//  void QByteArray::chop(qsizetype n)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray4chopEx(QByteArray *self, qsizetype n) {
  self->chop(n);
}

//  QByteArray &QByteArray::slice(qsizetype pos)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray5sliceEx(QByteArray *self, qsizetype pos) {
  return &(self->slice(pos));
}

//  QByteArray &QByteArray::slice(qsizetype pos, qsizetype n)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray5sliceExx(
    QByteArray *self,
    qsizetype pos,
    qsizetype n) {
  return &(self->slice(pos, n));
}

#if !defined(Q_QDOC)
//  QByteArray QByteArray::toLower() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray7toLowerEv(const QByteArray *self) {
  return new QByteArray(self->toLower());
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QByteArray QByteArray::toUpper() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray7toUpperEv(const QByteArray *self) {
  return new QByteArray(self->toUpper());
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QByteArray QByteArray::trimmed() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray7trimmedEv(const QByteArray *self) {
  return new QByteArray(self->trimmed());
}
#endif  // !defined(Q_QDOC)

#if !defined(Q_QDOC)
//  QByteArray QByteArray::simplified() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray10simplifiedEv(const QByteArray *self) {
  return new QByteArray(self->simplified());
}
#endif  // !defined(Q_QDOC)

//  QByteArray QByteArray::leftJustified(qsizetype width, char fill, bool
//      truncate) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QByteArray13leftJustifiedExcb(
    const QByteArray *self,
    qsizetype width,
    char fill,
    bool truncate) {
  return new QByteArray(self->leftJustified(width, fill, truncate));
}

//  QByteArray QByteArray::rightJustified(qsizetype width, char fill, bool
//      truncate) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QByteArray14rightJustifiedExcb(
    const QByteArray *self,
    qsizetype width,
    char fill,
    bool truncate) {
  return new QByteArray(self->rightJustified(width, fill, truncate));
}

//  QByteArray &QByteArray::prepend(char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7prependEc(QByteArray *self, char c) {
  return &(self->prepend(c));
}

//  QByteArray &QByteArray::prepend(qsizetype count, char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7prependExc(
    QByteArray *self,
    qsizetype count,
    char c) {
  return &(self->prepend(count, c));
}

//  QByteArray &QByteArray::prepend(const char *s)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7prependEPKc(
    QByteArray *self,
    const char *s) {
  return &(self->prepend(s));
}

//  QByteArray &QByteArray::prepend(const char *s, qsizetype len)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7prependEPKcx(
    QByteArray *self,
    const char *s,
    qsizetype len) {
  return &(self->prepend(s, len));
}

//  QByteArray &QByteArray::prepend(const QByteArray &a)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7prependERKS_(
    QByteArray *self,
    const QByteArray *a) {
  return &(self->prepend(*a));
}

//  QByteArray &QByteArray::prepend(QByteArrayView a)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7prependE14QByteArrayView(
    QByteArray *self,
    const QByteArrayView *a) {
  return &(self->prepend(*a));
}

//  QByteArray &QByteArray::append(char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6appendEc(QByteArray *self, char c) {
  return &(self->append(c));
}

//  QByteArray &QByteArray::append(qsizetype count, char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6appendExc(
    QByteArray *self,
    qsizetype count,
    char c) {
  return &(self->append(count, c));
}

//  QByteArray &QByteArray::append(const char *s)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6appendEPKc(
    QByteArray *self,
    const char *s) {
  return &(self->append(s));
}

//  QByteArray &QByteArray::append(const char *s, qsizetype len)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6appendEPKcx(
    QByteArray *self,
    const char *s,
    qsizetype len) {
  return &(self->append(s, len));
}

//  QByteArray &QByteArray::append(const QByteArray &a)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6appendERKS_(
    QByteArray *self,
    const QByteArray *a) {
  return &(self->append(*a));
}

//  QByteArray &QByteArray::append(QByteArrayView a)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6appendE14QByteArrayView(
    QByteArray *self,
    const QByteArrayView *a) {
  return &(self->append(*a));
}

//  QByteArray &QByteArray::assign(QByteArrayView v)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6assignE14QByteArrayView(
    QByteArray *self,
    const QByteArrayView *v) {
  return &(self->assign(*v));
}

//  QByteArray &QByteArray::assign(qsizetype n, char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6assignExc(
    QByteArray *self,
    qsizetype n,
    char c) {
  return &(self->assign(n, c));
}

//  QByteArray &QByteArray::insert(qsizetype i, QByteArrayView data)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6insertEx14QByteArrayView(
    QByteArray *self,
    qsizetype i,
    const QByteArrayView *data) {
  return &(self->insert(i, *data));
}

//  QByteArray &QByteArray::insert(qsizetype i, const char *s)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6insertExPKc(
    QByteArray *self,
    qsizetype i,
    const char *s) {
  return &(self->insert(i, s));
}

//  QByteArray &QByteArray::insert(qsizetype i, const QByteArray &data)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6insertExRKS_(
    QByteArray *self,
    qsizetype i,
    const QByteArray *data) {
  return &(self->insert(i, *data));
}

//  QByteArray &QByteArray::insert(qsizetype i, qsizetype count, char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6insertExxc(
    QByteArray *self,
    qsizetype i,
    qsizetype count,
    char c) {
  return &(self->insert(i, count, c));
}

//  QByteArray &QByteArray::insert(qsizetype i, char c)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6insertExc(
    QByteArray *self,
    qsizetype i,
    char c) {
  return &(self->insert(i, c));
}

//  QByteArray &QByteArray::insert(qsizetype i, const char *s, qsizetype len)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6insertExPKcx(
    QByteArray *self,
    qsizetype i,
    const char *s,
    qsizetype len) {
  return &(self->insert(i, s, len));
}

//  QByteArray &QByteArray::remove(qsizetype index, qsizetype len)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6removeExx(
    QByteArray *self,
    qsizetype index,
    qsizetype len) {
  return &(self->remove(index, len));
}

//  QByteArray &QByteArray::removeAt(qsizetype pos)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray8removeAtEx(
    QByteArray *self,
    qsizetype pos) {
  return &(self->removeAt(pos));
}

//  QByteArray &QByteArray::removeFirst()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray11removeFirstEv(QByteArray *self) {
  return &(self->removeFirst());
}

//  QByteArray &QByteArray::removeLast()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray10removeLastEv(QByteArray *self) {
  return &(self->removeLast());
}

//  QByteArray &QByteArray::replace(qsizetype index, qsizetype len, const
//      char *s, qsizetype alen)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7replaceExxPKcx(
    QByteArray *self,
    qsizetype index,
    qsizetype len,
    const char *s,
    qsizetype alen) {
  return &(self->replace(index, len, s, alen));
}

//  QByteArray &QByteArray::replace(qsizetype index, qsizetype len,
//      QByteArrayView s)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7replaceExx14QByteArrayView(
    QByteArray *self,
    qsizetype index,
    qsizetype len,
    const QByteArrayView *s) {
  return &(self->replace(index, len, *s));
}

//  QByteArray &QByteArray::replace(char before, QByteArrayView after)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7replaceEc14QByteArrayView(
    QByteArray *self,
    char before,
    const QByteArrayView *after) {
  return &(self->replace(before, *after));
}

//  QByteArray &QByteArray::replace(const char *before, qsizetype bsize,
//      const char *after, qsizetype asize)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7replaceEPKcxS1_x(
    QByteArray *self,
    const char *before,
    qsizetype bsize,
    const char *after,
    qsizetype asize) {
  return &(self->replace(before, bsize, after, asize));
}

//  QByteArray &QByteArray::replace(QByteArrayView before, QByteArrayView
//      after)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7replaceE14QByteArrayViewS0_(
    QByteArray *self,
    const QByteArrayView *before,
    const QByteArrayView *after) {
  return &(self->replace(*before, *after));
}

//  QByteArray &QByteArray::replace(char before, char after)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7replaceEcc(
    QByteArray *self,
    char before,
    char after) {
  return &(self->replace(before, after));
}

//  QByteArray &QByteArray::operator+=(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArraypLEc(QByteArray *self, char c) {
  self->operator+=(c);
}

//  QByteArray &QByteArray::operator+=(const char *s)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArraypLEPKc(QByteArray *self, const char *s) {
  self->operator+=(s);
}

//  QByteArray &QByteArray::operator+=(const QByteArray &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArraypLERKS_(QByteArray *self, const QByteArray *a) {
  self->operator+=(*a);
}

//  QByteArray &QByteArray::operator+=(QByteArrayView a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArraypLE14QByteArrayView(
    QByteArray *self,
    const QByteArrayView *a) {
  self->operator+=(*a);
}

//  QList<QByteArray> QByteArray::split(char sep) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK10QByteArray5splitEc(
    const QByteArray *self,
    char sep) {
  return new QList<QByteArray>(self->split(sep));
}

//  QByteArray QByteArray::repeated(qsizetype times) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QByteArray8repeatedEx(
    const QByteArray *self,
    qsizetype times) {
  return new QByteArray(self->repeated(times));
}

//  short QByteArray::toShort(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
short ritual_ZNK10QByteArray7toShortEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toShort(ok, base);
}

//  ushort QByteArray::toUShort(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
ushort ritual_ZNK10QByteArray8toUShortEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toUShort(ok, base);
}

//  int QByteArray::toInt(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QByteArray5toIntEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toInt(ok, base);
}

//  uint QByteArray::toUInt(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10QByteArray6toUIntEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toUInt(ok, base);
}

//  long QByteArray::toLong(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
long ritual_ZNK10QByteArray6toLongEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toLong(ok, base);
}

//  ulong QByteArray::toULong(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
ulong ritual_ZNK10QByteArray7toULongEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toULong(ok, base);
}

//  qlonglong QByteArray::toLongLong(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
qlonglong ritual_ZNK10QByteArray10toLongLongEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toLongLong(ok, base);
}

//  qulonglong QByteArray::toULongLong(bool *ok, int base) const
extern "C" Q_DECL_EXPORT
qulonglong ritual_ZNK10QByteArray11toULongLongEPbi(
    const QByteArray *self,
    bool *ok,
    int base) {
  return self->toULongLong(ok, base);
}

//  float QByteArray::toFloat(bool *ok) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10QByteArray7toFloatEPb(const QByteArray *self, bool *ok) {
  return self->toFloat(ok);
}

//  double QByteArray::toDouble(bool *ok) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK10QByteArray8toDoubleEPb(const QByteArray *self, bool *ok) {
  return self->toDouble(ok);
}

//  QByteArray QByteArray::toBase64(Base64Options options) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QByteArray8toBase64E6QFlagsINS_12Base64OptionEE(
    const QByteArray *self,
    int options) {
  return new QByteArray(
      self->toBase64(
          QFlags<QByteArray::Base64Option>::fromInt(options)));
}

//  QByteArray QByteArray::toHex(char separator) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QByteArray5toHexEc(
    const QByteArray *self,
    char separator) {
  return new QByteArray(self->toHex(separator));
}

//  QByteArray QByteArray::toPercentEncoding(const QByteArray &exclude, const
//      QByteArray &include, char percent) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QByteArray17toPercentEncodingERKS_S1_c(
    const QByteArray *self,
    const QByteArray *exclude,
    const QByteArray *include,
    char percent) {
  return new QByteArray(
      self->toPercentEncoding(
          *exclude,
          *include,
          percent));
}

#if !(QT_CORE_REMOVED_SINCE(6, 11))
//  QByteArray QByteArray::percentDecoded(char percent) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray14percentDecodedEc(
    const QByteArray *self,
    char percent) {
  return new QByteArray(self->percentDecoded(percent));
}
#endif  // !(QT_CORE_REMOVED_SINCE(6, 11))

//  QByteArray &QByteArray::setNum(short a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEsi(
    QByteArray *self,
    short a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(ushort a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEti(
    QByteArray *self,
    ushort a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(int a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEii(
    QByteArray *self,
    int a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(uint a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEji(
    QByteArray *self,
    uint a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(long a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEli(
    QByteArray *self,
    long a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(ulong a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEmi(
    QByteArray *self,
    ulong a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(qlonglong a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumExi(
    QByteArray *self,
    qlonglong a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(qulonglong a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEyi(
    QByteArray *self,
    qulonglong a0,
    int base) {
  return &(self->setNum(a0, base));
}

//  QByteArray &QByteArray::setNum(float a0, char format, int precision)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEfci(
    QByteArray *self,
    float a0,
    char format,
    int precision) {
  return &(self->setNum(a0, format, precision));
}

//  QByteArray &QByteArray::setNum(double a0, char format, int precision)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6setNumEdci(
    QByteArray *self,
    double a0,
    char format,
    int precision) {
  return &(self->setNum(a0, format, precision));
}

//  QByteArray &QByteArray::setRawData(const char *a, qsizetype n)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray10setRawDataEPKcx(
    QByteArray *self,
    const char *a,
    qsizetype n) {
  return &(self->setRawData(a, n));
}

//  QByteArray QByteArray::number(int a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberEii(int a0, int base) {
  return new QByteArray(QByteArray::number(a0, base));
}

//  QByteArray QByteArray::number(uint a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberEji(uint a0, int base) {
  return new QByteArray(QByteArray::number(a0, base));
}

//  QByteArray QByteArray::number(long a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberEli(long a0, int base) {
  return new QByteArray(QByteArray::number(a0, base));
}

//  QByteArray QByteArray::number(ulong a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberEmi(ulong a0, int base) {
  return new QByteArray(QByteArray::number(a0, base));
}

//  QByteArray QByteArray::number(qlonglong a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberExi(qlonglong a0, int base) {
  return new QByteArray(QByteArray::number(a0, base));
}

//  QByteArray QByteArray::number(qulonglong a0, int base)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberEyi(qulonglong a0, int base) {
  return new QByteArray(QByteArray::number(a0, base));
}

//  QByteArray QByteArray::number(double a0, char format, int precision)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray6numberEdci(
    double a0,
    char format,
    int precision) {
  return new QByteArray(QByteArray::number(a0, format, precision));
}

//  QByteArray QByteArray::fromRawData(const char *data, qsizetype size)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray11fromRawDataEPKcx(
    const char *data,
    qsizetype size) {
  return new QByteArray(QByteArray::fromRawData(data, size));
}

//  FromBase64Result QByteArray::fromBase64Encoding(QByteArray &&base64,
//      Base64Options options)
extern "C" Q_DECL_EXPORT
QByteArray::FromBase64Result *ritual_ZN10QByteArray18fromBase64EncodingEOS_6QFlagsINS_12Base64OptionEE(
    QByteArray *base64,
    int options) {
  return new QByteArray::FromBase64Result(
      QByteArray::fromBase64Encoding(
          std::move(*base64),
          QFlags<QByteArray::Base64Option>::fromInt(options)));
}

//  FromBase64Result QByteArray::fromBase64Encoding(const QByteArray &base64,
//      Base64Options options)
extern "C" Q_DECL_EXPORT
QByteArray::FromBase64Result *ritual_ZN10QByteArray18fromBase64EncodingERKS_6QFlagsINS_12Base64OptionEE(
    const QByteArray *base64,
    int options) {
  return new QByteArray::FromBase64Result(
      QByteArray::fromBase64Encoding(
          *base64,
          QFlags<QByteArray::Base64Option>::fromInt(options)));
}

//  QByteArray QByteArray::fromBase64(const QByteArray &base64, Base64Options
//      options)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray10fromBase64ERKS_6QFlagsINS_12Base64OptionEE(
    const QByteArray *base64,
    int options) {
  return new QByteArray(
      QByteArray::fromBase64(
          *base64,
          QFlags<QByteArray::Base64Option>::fromInt(options)));
}

//  QByteArray QByteArray::fromHex(const QByteArray &hexEncoded)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray7fromHexERKS_(
    const QByteArray *hexEncoded) {
  return new QByteArray(QByteArray::fromHex(*hexEncoded));
}

//  QByteArray QByteArray::fromPercentEncoding(const QByteArray &pctEncoded,
//      char percent)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray19fromPercentEncodingERKS_c(
    const QByteArray *pctEncoded,
    char percent) {
  return new QByteArray(
      QByteArray::fromPercentEncoding(
          *pctEncoded,
          percent));
}

//  QByteArray QByteArray::fromPercentEncoding(QByteArray &&pctEncoded, char
//      percent)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray19fromPercentEncodingEOS_c(
    QByteArray *pctEncoded,
    char percent) {
  return new QByteArray(
      QByteArray::fromPercentEncoding(
          std::move(*pctEncoded),
          percent));
}

//  iterator QByteArray::begin()
extern "C" Q_DECL_EXPORT
QByteArray::iterator ritual_ZN10QByteArray5beginEv(QByteArray *self) {
  return self->begin();
}

//  const_iterator QByteArray::begin() const
extern "C" Q_DECL_EXPORT
QByteArray::const_iterator ritual_ZNK10QByteArray5beginEv(
    const QByteArray *self) {
  return self->begin();
}

//  const_iterator QByteArray::cbegin() const
extern "C" Q_DECL_EXPORT
QByteArray::const_iterator ritual_ZNK10QByteArray6cbeginEv(
    const QByteArray *self) {
  return self->cbegin();
}

//  const_iterator QByteArray::constBegin() const
extern "C" Q_DECL_EXPORT
QByteArray::const_iterator ritual_ZNK10QByteArray10constBeginEv(
    const QByteArray *self) {
  return self->constBegin();
}

//  iterator QByteArray::end()
extern "C" Q_DECL_EXPORT
QByteArray::iterator ritual_ZN10QByteArray3endEv(QByteArray *self) {
  return self->end();
}

//  const_iterator QByteArray::end() const
extern "C" Q_DECL_EXPORT
QByteArray::const_iterator ritual_ZNK10QByteArray3endEv(
    const QByteArray *self) {
  return self->end();
}

//  const_iterator QByteArray::cend() const
extern "C" Q_DECL_EXPORT
QByteArray::const_iterator ritual_ZNK10QByteArray4cendEv(
    const QByteArray *self) {
  return self->cend();
}

//  const_iterator QByteArray::constEnd() const
extern "C" Q_DECL_EXPORT
QByteArray::const_iterator ritual_ZNK10QByteArray8constEndEv(
    const QByteArray *self) {
  return self->constEnd();
}

//  reverse_iterator QByteArray::rbegin()
extern "C" Q_DECL_EXPORT
QByteArray::reverse_iterator *ritual_ZN10QByteArray6rbeginEv(
    QByteArray *self) {
  return new QByteArray::reverse_iterator(self->rbegin());
}

//  reverse_iterator QByteArray::rend()
extern "C" Q_DECL_EXPORT
QByteArray::reverse_iterator *ritual_ZN10QByteArray4rendEv(
    QByteArray *self) {
  return new QByteArray::reverse_iterator(self->rend());
}

//  const_reverse_iterator QByteArray::rbegin() const
extern "C" Q_DECL_EXPORT
QByteArray::const_reverse_iterator *ritual_ZNK10QByteArray6rbeginEv(
    const QByteArray *self) {
  return new QByteArray::const_reverse_iterator(self->rbegin());
}

//  const_reverse_iterator QByteArray::rend() const
extern "C" Q_DECL_EXPORT
QByteArray::const_reverse_iterator *ritual_ZNK10QByteArray4rendEv(
    const QByteArray *self) {
  return new QByteArray::const_reverse_iterator(self->rend());
}

//  const_reverse_iterator QByteArray::crbegin() const
extern "C" Q_DECL_EXPORT
QByteArray::const_reverse_iterator *ritual_ZNK10QByteArray7crbeginEv(
    const QByteArray *self) {
  return new QByteArray::const_reverse_iterator(self->crbegin());
}

//  const_reverse_iterator QByteArray::crend() const
extern "C" Q_DECL_EXPORT
QByteArray::const_reverse_iterator *ritual_ZNK10QByteArray5crendEv(
    const QByteArray *self) {
  return new QByteArray::const_reverse_iterator(self->crend());
}

//  void QByteArray::push_back(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray9push_backEc(QByteArray *self, char c) {
  self->push_back(c);
}

//  void QByteArray::push_back(const char *s)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray9push_backEPKc(QByteArray *self, const char *s) {
  self->push_back(s);
}

//  void QByteArray::push_back(const QByteArray &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray9push_backERKS_(
    QByteArray *self,
    const QByteArray *a) {
  self->push_back(*a);
}

//  void QByteArray::push_back(QByteArrayView a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray9push_backE14QByteArrayView(
    QByteArray *self,
    const QByteArrayView *a) {
  self->push_back(*a);
}

//  void QByteArray::push_front(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray10push_frontEc(QByteArray *self, char c) {
  self->push_front(c);
}

//  void QByteArray::push_front(const char *c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray10push_frontEPKc(QByteArray *self, const char *c) {
  self->push_front(c);
}

//  void QByteArray::push_front(const QByteArray &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray10push_frontERKS_(
    QByteArray *self,
    const QByteArray *a) {
  self->push_front(*a);
}

//  void QByteArray::push_front(QByteArrayView a)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray10push_frontE14QByteArrayView(
    QByteArray *self,
    const QByteArrayView *a) {
  self->push_front(*a);
}

//  void QByteArray::shrink_to_fit()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QByteArray13shrink_to_fitEv(QByteArray *self) {
  self->shrink_to_fit();
}

//  iterator QByteArray::erase(const_iterator first, const_iterator last)
extern "C" Q_DECL_EXPORT
QByteArray::iterator ritual_ZN10QByteArray5eraseEPKcS1_(
    QByteArray *self,
    QByteArray::const_iterator first,
    QByteArray::const_iterator last) {
  return self->erase(first, last);
}

//  iterator QByteArray::erase(const_iterator it)
extern "C" Q_DECL_EXPORT
QByteArray::iterator ritual_ZN10QByteArray5eraseEPKc(
    QByteArray *self,
    QByteArray::const_iterator it) {
  return self->erase(it);
}

//  qsizetype QByteArray::max_size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray8max_sizeEv(const QByteArray *self) {
  return self->max_size();
}

//  QByteArray QByteArray::fromStdString(const std::string &s)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray13fromStdStringERKNSt7__cxx1112basic_stringIcSt11char_traitsIcESaIcEEE(
    const std::string *s) {
  return new QByteArray(QByteArray::fromStdString(*s));
}

//  std::string QByteArray::toStdString() const
extern "C" Q_DECL_EXPORT
std::string *ritual_ZNK10QByteArray11toStdStringB5cxx11Ev(
    const QByteArray *self) {
  return new std::string(self->toStdString());
}

//  qsizetype QByteArray::maxSize()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN10QByteArray7maxSizeEv() {
  return QByteArray::maxSize();
}

//  qsizetype QByteArray::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray4sizeEv(const QByteArray *self) {
  return self->size();
}

#if QT_DEPRECATED_SINCE(6, 4)
//  qsizetype QByteArray::count() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray5countEv(const QByteArray *self) {
  return self->count();
}
#endif  // QT_DEPRECATED_SINCE(6, 4)

//  qsizetype QByteArray::length() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QByteArray6lengthEv(const QByteArray *self) {
  return self->length();
}

//  bool QByteArray::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QByteArray6isNullEv(const QByteArray *self) {
  return self->isNull();
}

//  const DataPointer &QByteArray::data_ptr() const
extern "C" Q_DECL_EXPORT
const QByteArray::DataPointer *ritual_ZNK10QByteArray8data_ptrEv(
    const QByteArray *self) {
  return &(self->data_ptr());
}

//  DataPointer &QByteArray::data_ptr()
extern "C" Q_DECL_EXPORT
QByteArray::DataPointer *ritual_ZN10QByteArray8data_ptrEv(QByteArray *self) {
  return &(self->data_ptr());
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  QByteArray::QByteArray(const DataPointer &dd)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1ERK17QArrayDataPointerIcE(
    const QByteArray::DataPointer *dd) {
  return new QByteArray(*dd);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  QByteArray::QByteArray(DataPointer &&dd)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArrayC1EO17QArrayDataPointerIcE(
    QByteArray::DataPointer *dd) {
  return new QByteArray(std::move(*dd));
}

//  QByteArray QByteArray::nullTerminated() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNKR10QByteArray14nullTerminatedEv(
    const QByteArray *self) {
  return new QByteArray(self->nullTerminated());
}

//  QByteArray &QByteArray::nullTerminate()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10QByteArray13nullTerminateEv(QByteArray *self) {
  return &(self->nullTerminate());
}

//  bool operator==(const QByteArray &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QByteArrayS1_(
    const QByteArray *lhs,
    const QByteArray *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QByteArray &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QByteArrayS1_(
    const QByteArray *lhs,
    const QByteArray *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const QByteArray &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK10QByteArrayS1_(
    const QByteArray *lhs,
    const QByteArray *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const QByteArray &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK10QByteArrayS1_(
    const QByteArray *lhs,
    const QByteArray *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const QByteArray &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK10QByteArrayS1_(
    const QByteArray *lhs,
    const QByteArray *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const QByteArray &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK10QByteArrayS1_(
    const QByteArray *lhs,
    const QByteArray *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const QByteArray &lhs, const char &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QByteArrayRKc(const QByteArray *lhs, char rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const QByteArray &lhs, const char &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QByteArrayRKc(const QByteArray *lhs, char rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const QByteArray &lhs, const char &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK10QByteArrayRKc(const QByteArray *lhs, char rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const QByteArray &lhs, const char &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK10QByteArrayRKc(const QByteArray *lhs, char rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const QByteArray &lhs, const char &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK10QByteArrayRKc(const QByteArray *lhs, char rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const QByteArray &lhs, const char &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK10QByteArrayRKc(const QByteArray *lhs, char rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const char &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKcRK10QByteArray(char lhs, const QByteArray *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const char &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKcRK10QByteArray(char lhs, const QByteArray *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const char &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKcRK10QByteArray(char lhs, const QByteArray *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const char &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKcRK10QByteArray(char lhs, const QByteArray *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const char &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKcRK10QByteArray(char lhs, const QByteArray *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const char &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKcRK10QByteArray(char lhs, const QByteArray *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const QByteArray &lhs, const char *const &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QByteArrayRKPKc(
    const QByteArray *lhs,
    const char *const *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QByteArray &lhs, const char *const &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QByteArrayRKPKc(
    const QByteArray *lhs,
    const char *const *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const QByteArray &lhs, const char *const &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK10QByteArrayRKPKc(
    const QByteArray *lhs,
    const char *const *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const QByteArray &lhs, const char *const &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK10QByteArrayRKPKc(
    const QByteArray *lhs,
    const char *const *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const QByteArray &lhs, const char *const &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK10QByteArrayRKPKc(
    const QByteArray *lhs,
    const char *const *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const QByteArray &lhs, const char *const &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK10QByteArrayRKPKc(
    const QByteArray *lhs,
    const char *const *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const char *const &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKPKcRK10QByteArray(
    const char *const *lhs,
    const QByteArray *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const char *const &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKPKcRK10QByteArray(
    const char *const *lhs,
    const QByteArray *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const char *const &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKPKcRK10QByteArray(
    const char *const *lhs,
    const QByteArray *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const char *const &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKPKcRK10QByteArray(
    const char *const *lhs,
    const QByteArray *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const char *const &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKPKcRK10QByteArray(
    const char *const *lhs,
    const QByteArray *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const char *const &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKPKcRK10QByteArray(
    const char *const *lhs,
    const QByteArray *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const QByteArray &lhs, const std::nullptr_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QByteArrayRKDn(const QByteArray *lhs) {
  return operator==(*lhs, nullptr);
}

//  bool operator!=(const QByteArray &lhs, const std::nullptr_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QByteArrayRKDn(const QByteArray *lhs) {
  return operator!=(*lhs, nullptr);
}

//  bool operator<(const QByteArray &lhs, const std::nullptr_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK10QByteArrayRKDn(const QByteArray *lhs) {
  return operator<(*lhs, nullptr);
}

//  bool operator>(const QByteArray &lhs, const std::nullptr_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK10QByteArrayRKDn(const QByteArray *lhs) {
  return operator>(*lhs, nullptr);
}

//  bool operator<=(const QByteArray &lhs, const std::nullptr_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK10QByteArrayRKDn(const QByteArray *lhs) {
  return operator<=(*lhs, nullptr);
}

//  bool operator>=(const QByteArray &lhs, const std::nullptr_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK10QByteArrayRKDn(const QByteArray *lhs) {
  return operator>=(*lhs, nullptr);
}

//  bool operator==(const std::nullptr_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKDnRK10QByteArray(const QByteArray *rhs) {
  return operator==(nullptr, *rhs);
}

//  bool operator!=(const std::nullptr_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKDnRK10QByteArray(const QByteArray *rhs) {
  return operator!=(nullptr, *rhs);
}

//  bool operator<(const std::nullptr_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKDnRK10QByteArray(const QByteArray *rhs) {
  return operator<(nullptr, *rhs);
}

//  bool operator>(const std::nullptr_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKDnRK10QByteArray(const QByteArray *rhs) {
  return operator>(nullptr, *rhs);
}

//  bool operator<=(const std::nullptr_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKDnRK10QByteArray(const QByteArray *rhs) {
  return operator<=(nullptr, *rhs);
}

//  bool operator>=(const std::nullptr_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKDnRK10QByteArray(const QByteArray *rhs) {
  return operator>=(nullptr, *rhs);
}

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator==(const QByteArray &lhs, const QChar &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QByteArrayRK5QChar(
    const QByteArray *lhs,
    const QChar *rhs) {
  return operator==(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator!=(const QByteArray &lhs, const QChar &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QByteArrayRK5QChar(
    const QByteArray *lhs,
    const QChar *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<(const QByteArray &lhs, const QChar &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK10QByteArrayRK5QChar(
    const QByteArray *lhs,
    const QChar *rhs) {
  return operator<(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>(const QByteArray &lhs, const QChar &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK10QByteArrayRK5QChar(
    const QByteArray *lhs,
    const QChar *rhs) {
  return operator>(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<=(const QByteArray &lhs, const QChar &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK10QByteArrayRK5QChar(
    const QByteArray *lhs,
    const QChar *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>=(const QByteArray &lhs, const QChar &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK10QByteArrayRK5QChar(
    const QByteArray *lhs,
    const QChar *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator==(const QChar &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK5QCharRK10QByteArray(
    const QChar *lhs,
    const QByteArray *rhs) {
  return operator==(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator!=(const QChar &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK5QCharRK10QByteArray(
    const QChar *lhs,
    const QByteArray *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<(const QChar &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK5QCharRK10QByteArray(
    const QChar *lhs,
    const QByteArray *rhs) {
  return operator<(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>(const QChar &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK5QCharRK10QByteArray(
    const QChar *lhs,
    const QByteArray *rhs) {
  return operator>(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<=(const QChar &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK5QCharRK10QByteArray(
    const QChar *lhs,
    const QByteArray *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>=(const QChar &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK5QCharRK10QByteArray(
    const QChar *lhs,
    const QByteArray *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator==(const QByteArray &lhs, const char16_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QByteArrayRKDs(const QByteArray *lhs, char16_t rhs) {
  return operator==(*lhs, rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator!=(const QByteArray &lhs, const char16_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QByteArrayRKDs(const QByteArray *lhs, char16_t rhs) {
  return operator!=(*lhs, rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<(const QByteArray &lhs, const char16_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK10QByteArrayRKDs(const QByteArray *lhs, char16_t rhs) {
  return operator<(*lhs, rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>(const QByteArray &lhs, const char16_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK10QByteArrayRKDs(const QByteArray *lhs, char16_t rhs) {
  return operator>(*lhs, rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<=(const QByteArray &lhs, const char16_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK10QByteArrayRKDs(const QByteArray *lhs, char16_t rhs) {
  return operator<=(*lhs, rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>=(const QByteArray &lhs, const char16_t &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK10QByteArrayRKDs(const QByteArray *lhs, char16_t rhs) {
  return operator>=(*lhs, rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator==(const char16_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKDsRK10QByteArray(char16_t lhs, const QByteArray *rhs) {
  return operator==(lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator!=(const char16_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKDsRK10QByteArray(char16_t lhs, const QByteArray *rhs) {
  return operator!=(lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<(const char16_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKDsRK10QByteArray(char16_t lhs, const QByteArray *rhs) {
  return operator<(lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>(const char16_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKDsRK10QByteArray(char16_t lhs, const QByteArray *rhs) {
  return operator>(lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator<=(const char16_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKDsRK10QByteArray(char16_t lhs, const QByteArray *rhs) {
  return operator<=(lhs, *rhs);
}
#endif

#if !defined(QT_NO_CAST_FROM_ASCII) && \
    !defined(QT_RESTRICTED_CAST_FROM_ASCII)
//  bool operator>=(const char16_t &lhs, const QByteArray &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKDsRK10QByteArray(char16_t lhs, const QByteArray *rhs) {
  return operator>=(lhs, *rhs);
}
#endif














//  QList<QByteArray>::QList()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_list_make_QByteArray() {
  return new QList<QByteArray>();
}

//  void QList<QByteArray>::append(const QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QByteArray(
    QList<QByteArray> *self,
    const QByteArray *element) {
  self->append(*element);
}

//  qsizetype QList<QByteArray>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QByteArray(const QList<QByteArray> *self) {
  return self->size();
}

//  const QByteArray &QList<QByteArray>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_list_at_QByteArray(
    const QList<QByteArray> *self,
    long long index) {
  return new QByteArray(self->at(index));
}

//  QList<QByteArray>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QByteArray(QList<QByteArray> *self) {
  delete self;
}

//  QHash<int, QByteArray>: QHash<int, QByteArray>()
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_map_make_QHash_int_QByteArray() {
  return new QHash<int, QByteArray>();
}

//  QHash<int, QByteArray>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QByteArray(
    QHash<int, QByteArray> *self,
    int key,
    const QByteArray *value) {
  self->insert(key, *value);
}

//  QHash<int, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QByteArray(
    const QHash<int, QByteArray> *self) {
  return self->size();
}

//  QHash<int, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QByteArray(
    const QHash<int, QByteArray> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QHash_int_QByteArray(
    const QHash<int, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QHash<int, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QByteArray(
    const QHash<int, QByteArray> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QHash_int_QByteArray(
    const QHash<int, QByteArray> *self,
    int key) {
  return new QByteArray(self->value(key));
}

//  QHash<int, QByteArray>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QByteArray(QHash<int, QByteArray> *self) {
  delete self;
}

//  a std::string_view a ritual of QByteArray gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QByteArray__std_string_view(std::string_view *self) {
  delete self;
}

//  a QByteArray::reverse_iterator a ritual of QByteArray gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QByteArray__QByteArray_reverse_iterator(
    QByteArray::reverse_iterator *self) {
  delete self;
}

//  a QByteArray::const_reverse_iterator a ritual of QByteArray gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QByteArray__QByteArray_const_reverse_iterator(
    QByteArray::const_reverse_iterator *self) {
  delete self;
}

//  a std::string a ritual of QByteArray gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QByteArray__std_string(std::string *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QMap<int,
//  QByteArray::FromBase64Result>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QByteArray::FromBase64Result>: QMap<int, QByteArray::FromBase64Result>()
extern "C" Q_DECL_EXPORT
QMap<int, QByteArray::FromBase64Result> *ritual_map_make_QMap_int_QByteArray() {
  return new QMap<int, QByteArray::FromBase64Result>();
}

//  QMap<int, QByteArray::FromBase64Result>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QByteArray(
    QMap<int, QByteArray::FromBase64Result> *self,
    int key,
    const QByteArray::FromBase64Result *value) {
  self->insert(key, *value);
}

//  QMap<int, QByteArray::FromBase64Result>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QByteArray(
    const QMap<int, QByteArray::FromBase64Result> *self) {
  return self->size();
}

//  QMap<int, QByteArray::FromBase64Result>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QByteArray(
    const QMap<int, QByteArray::FromBase64Result> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QByteArray::FromBase64Result>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray::FromBase64Result *ritual_map_value_QMap_int_QByteArray(
    const QMap<int, QByteArray::FromBase64Result> *self,
    long long index) {
  return new QByteArray::FromBase64Result(*std::next(self->constBegin(), index));
}

//  QMap<int, QByteArray::FromBase64Result>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QByteArray(
    const QMap<int, QByteArray::FromBase64Result> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QByteArray::FromBase64Result>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray::FromBase64Result *ritual_map_get_QMap_int_QByteArray(
    const QMap<int, QByteArray::FromBase64Result> *self,
    int key) {
  return new QByteArray::FromBase64Result(self->value(key));
}

//  QMap<int, QByteArray::FromBase64Result>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QByteArray(QMap<int, QByteArray::FromBase64Result> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QByteArray>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_qset_make_QByteArray() {
  return new QSet<QByteArray>();
}

//  void QSet<QByteArray>::insert(const QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QByteArray(
    QSet<QByteArray> *self,
    const QByteArray *element) {
  self->insert(*element);
}

//  qsizetype QSet<QByteArray>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QByteArray(const QSet<QByteArray> *self) {
  return self->size();
}

//  const QByteArray &QSet<QByteArray>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_qset_at_QByteArray(
    const QSet<QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->cbegin(), index));
}

//  QSet<QByteArray>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QByteArray(QSet<QByteArray> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<QByteArray, QByteArray>: QHash<QByteArray, QByteArray>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QByteArray> *ritual_map_make_QHash_QByteArray_QByteArray() {
  return new QHash<QByteArray, QByteArray>();
}

//  QHash<QByteArray, QByteArray>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_QByteArray(
    QHash<QByteArray, QByteArray> *self,
    const QByteArray *key,
    const QByteArray *value) {
  self->insert(*key, *value);
}

//  QHash<QByteArray, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_QByteArray(
    const QHash<QByteArray, QByteArray> *self) {
  return self->size();
}

//  QHash<QByteArray, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_QByteArray(
    const QHash<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QHash_QByteArray_QByteArray(
    const QHash<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QHash<QByteArray, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_QByteArray(
    const QHash<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QHash_QByteArray_QByteArray(
    const QHash<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return new QByteArray(self->value(*key));
}

//  QHash<QByteArray, QByteArray>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_QByteArray(
    QHash<QByteArray, QByteArray> *self) {
  delete self;
}

//  QMultiHash<quint16, QByteArray>: QMultiHash<quint16, QByteArray>()
extern "C" Q_DECL_EXPORT
QMultiHash<quint16, QByteArray> *ritual_map_make_QMultiHash_quint16_QByteArray() {
  return new QMultiHash<quint16, QByteArray>();
}

//  QMultiHash<quint16, QByteArray>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_quint16_QByteArray(
    QMultiHash<quint16, QByteArray> *self,
    quint16 key,
    const QByteArray *value) {
  self->insert(key, *value);
}

//  QMultiHash<quint16, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_quint16_QByteArray(
    const QMultiHash<quint16, QByteArray> *self) {
  return self->size();
}

//  QMultiHash<quint16, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
quint16 ritual_map_key_QMultiHash_quint16_QByteArray(
    const QMultiHash<quint16, QByteArray> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMultiHash<quint16, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QMultiHash_quint16_QByteArray(
    const QMultiHash<quint16, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QMultiHash<quint16, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_quint16_QByteArray(
    const QMultiHash<quint16, QByteArray> *self,
    quint16 key) {
  return self->contains(key);
}

//  QMultiHash<quint16, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QMultiHash_quint16_QByteArray(
    const QMultiHash<quint16, QByteArray> *self,
    quint16 key) {
  return new QByteArray(self->value(key));
}

//  QMultiHash<quint16, QByteArray>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_quint16_QByteArray(
    QMultiHash<quint16, QByteArray> *self) {
  delete self;
}

//  QMultiHash<QByteArray, QByteArray>: QMultiHash<QByteArray, QByteArray>()
extern "C" Q_DECL_EXPORT
QMultiHash<QByteArray, QByteArray> *ritual_map_make_QMultiHash_QByteArray_QByteArray() {
  return new QMultiHash<QByteArray, QByteArray>();
}

//  QMultiHash<QByteArray, QByteArray>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QByteArray_QByteArray(
    QMultiHash<QByteArray, QByteArray> *self,
    const QByteArray *key,
    const QByteArray *value) {
  self->insert(*key, *value);
}

//  QMultiHash<QByteArray, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QByteArray_QByteArray(
    const QMultiHash<QByteArray, QByteArray> *self) {
  return self->size();
}

//  QMultiHash<QByteArray, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QMultiHash_QByteArray_QByteArray(
    const QMultiHash<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QMultiHash<QByteArray, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QMultiHash_QByteArray_QByteArray(
    const QMultiHash<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QMultiHash<QByteArray, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QByteArray_QByteArray(
    const QMultiHash<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QMultiHash<QByteArray, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QMultiHash_QByteArray_QByteArray(
    const QMultiHash<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return new QByteArray(self->value(*key));
}

//  QMultiHash<QByteArray, QByteArray>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QByteArray_QByteArray(
    QMultiHash<QByteArray, QByteArray> *self) {
  delete self;
}

//  QMultiMap<QByteArray, QByteArray>: QMultiMap<QByteArray, QByteArray>()
extern "C" Q_DECL_EXPORT
QMultiMap<QByteArray, QByteArray> *ritual_map_make_QMultiMap_QByteArray_QByteArray() {
  return new QMultiMap<QByteArray, QByteArray>();
}

//  QMultiMap<QByteArray, QByteArray>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiMap_QByteArray_QByteArray(
    QMultiMap<QByteArray, QByteArray> *self,
    const QByteArray *key,
    const QByteArray *value) {
  self->insert(*key, *value);
}

//  QMultiMap<QByteArray, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiMap_QByteArray_QByteArray(
    const QMultiMap<QByteArray, QByteArray> *self) {
  return self->size();
}

//  QMultiMap<QByteArray, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QMultiMap_QByteArray_QByteArray(
    const QMultiMap<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QMultiMap<QByteArray, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QMultiMap_QByteArray_QByteArray(
    const QMultiMap<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QMultiMap<QByteArray, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiMap_QByteArray_QByteArray(
    const QMultiMap<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QMultiMap<QByteArray, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QMultiMap_QByteArray_QByteArray(
    const QMultiMap<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return new QByteArray(self->value(*key));
}

//  QMultiMap<QByteArray, QByteArray>: ~QMultiMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiMap_QByteArray_QByteArray(
    QMultiMap<QByteArray, QByteArray> *self) {
  delete self;
}

//  QMap<QByteArray, QByteArray>: QMap<QByteArray, QByteArray>()
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_map_make_QMap_QByteArray_QByteArray() {
  return new QMap<QByteArray, QByteArray>();
}

//  QMap<QByteArray, QByteArray>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QByteArray_QByteArray(
    QMap<QByteArray, QByteArray> *self,
    const QByteArray *key,
    const QByteArray *value) {
  self->insert(*key, *value);
}

//  QMap<QByteArray, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QByteArray_QByteArray(
    const QMap<QByteArray, QByteArray> *self) {
  return self->size();
}

//  QMap<QByteArray, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QMap_QByteArray_QByteArray(
    const QMap<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QMap<QByteArray, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QMap_QByteArray_QByteArray(
    const QMap<QByteArray, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QMap<QByteArray, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QByteArray_QByteArray(
    const QMap<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QMap<QByteArray, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QMap_QByteArray_QByteArray(
    const QMap<QByteArray, QByteArray> *self,
    const QByteArray *key) {
  return new QByteArray(self->value(*key));
}

//  QMap<QByteArray, QByteArray>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QByteArray_QByteArray(
    QMap<QByteArray, QByteArray> *self) {
  delete self;
}

//  QHash<QByteArray, bool>: QHash<QByteArray, bool>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, bool> *ritual_map_make_QHash_QByteArray_bool() {
  return new QHash<QByteArray, bool>();
}

//  QHash<QByteArray, bool>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_bool(
    QHash<QByteArray, bool> *self,
    const QByteArray *key,
    bool value) {
  self->insert(*key, value);
}

//  QHash<QByteArray, bool>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_bool(
    const QHash<QByteArray, bool> *self) {
  return self->size();
}

//  QHash<QByteArray, bool>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_bool(
    const QHash<QByteArray, bool> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, bool>: the value at a place
extern "C" Q_DECL_EXPORT
bool ritual_map_value_QHash_QByteArray_bool(
    const QHash<QByteArray, bool> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QByteArray, bool>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_bool(
    const QHash<QByteArray, bool> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, bool>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_get_QHash_QByteArray_bool(
    const QHash<QByteArray, bool> *self,
    const QByteArray *key) {
  return self->value(*key);
}

//  QHash<QByteArray, bool>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_bool(QHash<QByteArray, bool> *self) {
  delete self;
}

//  QHash<QByteArray, int>: QHash<QByteArray, int>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, int> *ritual_map_make_QHash_QByteArray_int() {
  return new QHash<QByteArray, int>();
}

//  QHash<QByteArray, int>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_int(
    QHash<QByteArray, int> *self,
    const QByteArray *key,
    int value) {
  self->insert(*key, value);
}

//  QHash<QByteArray, int>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_int(
    const QHash<QByteArray, int> *self) {
  return self->size();
}

//  QHash<QByteArray, int>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_int(
    const QHash<QByteArray, int> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, int>: the value at a place
extern "C" Q_DECL_EXPORT
int ritual_map_value_QHash_QByteArray_int(
    const QHash<QByteArray, int> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QByteArray, int>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_int(
    const QHash<QByteArray, int> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, int>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
int ritual_map_get_QHash_QByteArray_int(
    const QHash<QByteArray, int> *self,
    const QByteArray *key) {
  return self->value(*key);
}

//  QHash<QByteArray, int>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_int(QHash<QByteArray, int> *self) {
  delete self;
}

//  QMultiMap<QString, QByteArray>: QMultiMap<QString, QByteArray>()
extern "C" Q_DECL_EXPORT
QMultiMap<QString, QByteArray> *ritual_map_make_QMultiMap_QString_QByteArray() {
  return new QMultiMap<QString, QByteArray>();
}

//  QMultiMap<QString, QByteArray>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiMap_QString_QByteArray(
    QMultiMap<QString, QByteArray> *self,
    const QString *key,
    const QByteArray *value) {
  self->insert(*key, *value);
}

//  QMultiMap<QString, QByteArray>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiMap_QString_QByteArray(
    const QMultiMap<QString, QByteArray> *self) {
  return self->size();
}

//  QMultiMap<QString, QByteArray>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMultiMap_QString_QByteArray(
    const QMultiMap<QString, QByteArray> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMultiMap<QString, QByteArray>: the value at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_value_QMultiMap_QString_QByteArray(
    const QMultiMap<QString, QByteArray> *self,
    long long index) {
  return new QByteArray(*std::next(self->constBegin(), index));
}

//  QMultiMap<QString, QByteArray>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiMap_QString_QByteArray(
    const QMultiMap<QString, QByteArray> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMultiMap<QString, QByteArray>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_get_QMultiMap_QString_QByteArray(
    const QMultiMap<QString, QByteArray> *self,
    const QString *key) {
  return new QByteArray(self->value(*key));
}

//  QMultiMap<QString, QByteArray>: ~QMultiMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiMap_QString_QByteArray(
    QMultiMap<QString, QByteArray> *self) {
  delete self;
}

//  Added by hand on 2026-12-06, for QByteArray.removeIf; on Qt's public
//  API since 2026-12-08: runs Qt's public template 'qsizetype
//  erase_if(QByteArray &ba, Predicate pred)', which removes as 'QByteArray
//  &QByteArray::removeIf<Predicate>(Predicate pred)' does and gives how
//  many went, with a predicate that asks 'call' about each byte, a
//  function of C that Python made of a function of Python. 'call' answers 1 to
//  have the byte removed, 0 to have it kept, and anything else when the
//  function of Python raised: it is then asked no more. Qt's template
//  runs on a copy of the array, which shares its bytes with the array
//  until the first of them goes, and the array takes the copy only when
//  all went well. So a function of Python that raises, or that changes
//  the very array it is asked about, leaves no array half done and no
//  memory read that is gone. Gives how many bytes were removed.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_byte_array_remove_if(
    QByteArray *self,
    int (*call)(char)) {
  QByteArray work(*self);
  bool failed = false;
  const qsizetype removed = erase_if(
      work,
      [call, &failed](char element) {
        if (failed)
          return false;
        const int answer = call(element);
        failed = answer != 0 && answer != 1;
        return answer == 1;
      });
  if (failed || removed == 0)
    return 0;
  self->swap(work);
  return removed;
}

//  Added by hand on 2026-12-06, for QByteArray.fromStdString: makes the
//  C++ std::string the ritual of Qt's 'QByteArray
//  QByteArray::fromStdString(const std::string &s)' reads, of 'size'
//  bytes from 'data', zero bytes too, which Python gives as 'bytes'. The
//  ritual 'ritual_drop_QByteArray__std_string' removes it.
extern "C" Q_DECL_EXPORT
std::string *ritual_cute_byte_array_std_string_make(
    const char *data,
    qsizetype size) {
  if (size <= 0)
    return new std::string();
  return new std::string(data, static_cast<std::size_t>(size));
}

//  Added by hand on 2026-12-06, for QByteArray.toStdString: where the
//  bytes of the std::string the ritual of Qt's 'std::string
//  QByteArray::toStdString() const' gave begin. Python reads them for as
//  many bytes as 'ritual_cute_byte_array_std_string_size' says, zero
//  bytes too, before the std::string is removed.
extern "C" Q_DECL_EXPORT
const char *ritual_cute_byte_array_std_string_data(const std::string *self) {
  return self->data();
}

//  Added by hand on 2026-12-06, for QByteArray.toStdString: how many bytes
//  the std::string the ritual of Qt's 'std::string
//  QByteArray::toStdString() const' gave holds.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_byte_array_std_string_size(const std::string *self) {
  return static_cast<qsizetype>(self->size());
}

//  Added by hand on 2026-12-12, for the cute class
//  QByteArray.const_reverse_iterator, Python's side of Qt's
//  'QByteArray::const_reverse_iterator', which rbegin, rend, crbegin and
//  crend give: C++'s 'std::reverse_iterator<const char *>', which stands at
//  an element and goes from the last to the first. Each ritual is one
//  operator C++ writes on such an iterator, on one the rituals of rbegin and
//  the like made with 'new', which
//  'ritual_drop_QByteArray__QByteArray_const_reverse_iterator' removes.

//  reference reverse_iterator::operator[](difference_type n) const:
//  the byte 'n' steps on from where the iterator stands; with 0, C++'s
//  '*it'.
extern "C" Q_DECL_EXPORT
char ritual_cute_byte_array_reverse_iterator_at(
    const QByteArray::const_reverse_iterator *self,
    qsizetype n) {
  return (*self)[n];
}

//  difference_type operator-(const reverse_iterator &x, const
//      reverse_iterator &y): how many steps 'y' takes to stand where 'x'
//  stands.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_byte_array_reverse_iterator_minus(
    const QByteArray::const_reverse_iterator *x,
    const QByteArray::const_reverse_iterator *y) {
  return *x - *y;
}

//  bool operator==(const reverse_iterator &x, const reverse_iterator &y)
extern "C" Q_DECL_EXPORT
bool ritual_cute_byte_array_reverse_iterator_equal(
    const QByteArray::const_reverse_iterator *x,
    const QByteArray::const_reverse_iterator *y) {
  return *x == *y;
}

//  reverse_iterator &reverse_iterator::operator+=(difference_type n): 'n'
//  steps on, back with 'n' below 0, as 'operator-=(-n)'; '++' is 1, '--'
//  is -1.
extern "C" Q_DECL_EXPORT
void ritual_cute_byte_array_reverse_iterator_step(
    QByteArray::const_reverse_iterator *self,
    qsizetype n) {
  *self += n;
}

//  reverse_iterator reverse_iterator::operator+(difference_type n) const:
//  a new iterator 'n' steps on, back with 'n' below 0, as 'operator-(-n)',
//  which 'ritual_drop_QByteArray__QByteArray_const_reverse_iterator'
//  removes.
extern "C" Q_DECL_EXPORT
QByteArray::const_reverse_iterator *
ritual_cute_byte_array_reverse_iterator_plus(
    const QByteArray::const_reverse_iterator *self,
    qsizetype n) {
  return new QByteArray::const_reverse_iterator(*self + n);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QByteArray, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QByteArray() {
  return new QMetaType(QMetaType::fromType<QByteArray>());
}

//  the QMetaType of QList<QByteArray>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QByteArray() {
  return new QMetaType(QMetaType::fromType<QList<QByteArray>>());
}

//  the QMetaSequence of QList<QByteArray>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QByteArray() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QByteArray>>());
}

//  the QMetaType of QSet<QByteArray>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QByteArray() {
  return new QMetaType(QMetaType::fromType<QSet<QByteArray>>());
}

//  the QMetaSequence of QSet<QByteArray>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QByteArray() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QByteArray>>());
}

//  the QMetaAssociation of QSet<QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QByteArray() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QByteArray>>());
}

//  the QMetaType of QHash<QByteArray, QByteArray>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_QByteArray() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, QByteArray>>());
}

//  the QMetaAssociation of QHash<QByteArray, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, QByteArray>>());
}

//  the QMetaType of QMultiHash<quint16, QByteArray>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_quint16_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMultiHash<quint16, QByteArray>>());
}

//  the QMetaAssociation of QMultiHash<quint16, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_quint16_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<quint16, QByteArray>>());
}

//  the QMetaType of QMultiHash<QByteArray, QByteArray>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_QByteArray_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMultiHash<QByteArray, QByteArray>>());
}

//  the QMetaAssociation of QMultiHash<QByteArray, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_QByteArray_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<QByteArray, QByteArray>>());
}

//  the QMetaType of QMultiMap<QByteArray, QByteArray>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiMap_QByteArray_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMultiMap<QByteArray, QByteArray>>());
}

//  the QMetaAssociation of QMultiMap<QByteArray, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiMap_QByteArray_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiMap<QByteArray, QByteArray>>());
}

//  the QMetaType of QMap<int, QByteArray>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMap<int, QByteArray>>());
}

//  the QMetaAssociation of QMap<int, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QByteArray>>());
}

//  the QMetaType of QMap<QByteArray, QByteArray>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QByteArray_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMap<QByteArray, QByteArray>>());
}

//  the QMetaAssociation of QMap<QByteArray, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QByteArray_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QByteArray, QByteArray>>());
}

//  the QMetaType of QHash<int, QByteArray>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QByteArray() {
  return new QMetaType(QMetaType::fromType<QHash<int, QByteArray>>());
}

//  the QMetaAssociation of QHash<int, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QByteArray>>());
}

//  the QMetaType of QHash<QByteArray, bool>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_bool() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, bool>>());
}

//  the QMetaAssociation of QHash<QByteArray, bool>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_bool() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, bool>>());
}

//  the QMetaType of QHash<QByteArray, int>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_int() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, int>>());
}

//  the QMetaAssociation of QHash<QByteArray, int>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_int() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, int>>());
}

//  the QMetaType of QMultiMap<QString, QByteArray>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiMap_QString_QByteArray() {
  return new QMetaType(QMetaType::fromType<QMultiMap<QString, QByteArray>>());
}

//  the QMetaAssociation of QMultiMap<QString, QByteArray>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiMap_QString_QByteArray() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiMap<QString, QByteArray>>());
}

//  How many bytes 'QByteArray QByteArrayList::join(QByteArrayView sep) const'
//  gives, for a separator of so many bytes. Written by hand.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_byte_array_list_join_size(
    const QList<QByteArray> *self,
    qsizetype separator) {
  qsizetype size = self->isEmpty() ? 0 : (self->size() - 1) * separator;
  for (const QByteArray &one : *self) {
    size += one.size();
  }
  return size;
}

//  QByteArray QByteArrayList::join(QByteArrayView sep) const, of the bytes
//  that begin at an address, and how many there are. Written by hand.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_byte_array_list_join(
    const QList<QByteArray> *self,
    const char *separator,
    qsizetype size) {
  return new QByteArray(self->join(QByteArrayView(separator, size)));
}
