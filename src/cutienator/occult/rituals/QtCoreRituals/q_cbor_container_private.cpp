//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcborvalue_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 2. Kept
//  as it is when the generator runs again. Edited by hand on 2026-12-05:
//  the ritual of 'QCborContainerPrivate::compareUtf8(const
//  QtCbor::ByteData *, QStringView)' was left out on every system, as
//  that inline function calls 'QUtf8::compareUtf8(QByteArrayView,
//  QStringView, Qt::CaseSensitivity)', which Qt's library does not
//  export; its code (and the plain 'simdCompareAscii' it calls) is now
//  copied from Qt's source below.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qcborvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qcborvalue.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qcborvalue.h>
#include <QtCore/private/qcborvalue_p.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qcborarray.h>
#include <QtCore/qcbormap.h>
#if QT_CONFIG(cborstreamreader)
#include <QtCore/qcborstreamreader.h>
#endif
#if QT_CONFIG(cborstreamwriter)
#include <QtCore/qcborstreamwriter.h>
#endif
#include <QtCore/qdebug.h>
#include <QtCore/qendian.h>
#include <QtCore/qlocale.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qtimezone.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/private/qsimd_p.h>
#include <new>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/serialization/qcborvalue.cpp, line 1108, as _ZN21QCborContainerPrivate20appendNonAsciiStringE11QStringView
inline void QCborContainerPrivate::appendNonAsciiString(QStringView s)
{
    appendByteData(reinterpret_cast<const char *>(s.utf16()), s.size() * 2,
                   QCborValue::String, QtCbor::Element::StringIsUtf16);
}

//  from src/corelib/text/qstringconverter.cpp, line 675, as local:qstringconverter.cpp:simdCompareAscii
//  Copied by hand on 2026-12-05. This is the version Qt uses where it has
//  no SIMD code for it (Qt's ARM version is this same empty one); Qt's
//  SSE2 version only compares faster and gives the same result.
static void simdCompareAscii(const qchar8_t *&, const qchar8_t *, const char16_t *&, const char16_t *)
{
}

//  from src/corelib/text/qstringconverter.cpp, line 1043, as _ZN5QUtf811compareUtf8E14QByteArrayView11QStringViewN2Qt15CaseSensitivityE
//  Copied by hand on 2026-12-05.
inline int QUtf8::compareUtf8(QByteArrayView utf8, QStringView utf16, Qt::CaseSensitivity cs) noexcept
{
    auto src1 = reinterpret_cast<const qchar8_t *>(utf8.data());
    auto end1 = src1 + utf8.size();
    auto src2 = reinterpret_cast<const char16_t *>(utf16.data());
    auto end2 = src2 + utf16.size();

    do {
        simdCompareAscii(src1, end1, src2, end2);

        if (src1 < end1 && src2 < end2) {
            char32_t uc1 = QUtf8Functions::nextUcs4FromUtf8(src1, end1);
            char32_t uc2 = *src2++;

            if (uc1 >= 0x80) {
                // Only decode the UTF-16 surrogate pair if the UTF-8 code point
                // wasn't US-ASCII (a surrogate cannot match US-ASCII).
                if (QChar::isHighSurrogate(uc2) && src2 < end2 && QChar::isLowSurrogate(*src2))
                    uc2 = QChar::surrogateToUcs4(uc2, *src2++);
            }
            if (cs == Qt::CaseInsensitive) {
                uc1 = QChar::toCaseFolded(uc1);
                uc2 = QChar::toCaseFolded(uc2);
            }
            if (uc1 != uc2)
                return int(uc1) - int(uc2);
        }
    } while (src1 < end1 && src2 < end2);

    // the shorter string sorts first
    return (end1 > src1) - int(end2 > src2);
}
//  -----------------------------------------------------------------------

//  QCborContainerPrivate::QCborContainerPrivate()
extern "C" Q_DECL_EXPORT
QCborContainerPrivate *ritual_ZN21QCborContainerPrivateC1Ev() {
  return new QCborContainerPrivate();
}

//  QCborContainerPrivate::QCborContainerPrivate(const QCborContainerPrivate
//      &a0)
extern "C" Q_DECL_EXPORT
QCborContainerPrivate *ritual_ZN21QCborContainerPrivateC1ERKS_(
    const QCborContainerPrivate *a0) {
  return new QCborContainerPrivate(*a0);
}

//  QCborContainerPrivate::QCborContainerPrivate(QCborContainerPrivate &&a0)
extern "C" Q_DECL_EXPORT
QCborContainerPrivate *ritual_ZN21QCborContainerPrivateC1EOS_(
    QCborContainerPrivate *a0) {
  return new QCborContainerPrivate(std::move(*a0));
}

//  qptrdiff QCborContainerPrivate::addByteDataImpl(QByteArray &target,
//      QByteArray::size_type &targetUsed, const char *block, qsizetype len)
extern "C" Q_DECL_EXPORT
qptrdiff ritual_ZN21QCborContainerPrivate15addByteDataImplER10QByteArrayRxPKcx(
    QByteArray *target,
    QByteArray::size_type *targetUsed,
    const char *block,
    qsizetype len) {
  return QCborContainerPrivate::addByteDataImpl(
      *target,
      *targetUsed,
      block,
      len);
}

//  qptrdiff QCborContainerPrivate::addByteData(const char *block, qsizetype
//      len)
extern "C" Q_DECL_EXPORT
qptrdiff ritual_ZN21QCborContainerPrivate11addByteDataEPKcx(
    QCborContainerPrivate *self,
    const char *block,
    qsizetype len) {
  return self->addByteData(block, len);
}

//  const QtCbor::ByteData *QCborContainerPrivate::byteData(QtCbor::Element
//      e) const
extern "C" Q_DECL_EXPORT
const QtCbor::ByteData *ritual_ZNK21QCborContainerPrivate8byteDataEN6QtCbor7ElementE(
    const QCborContainerPrivate *self,
    const QtCbor::Element *e) {
  return self->byteData(*e);
}

//  const QtCbor::ByteData *QCborContainerPrivate::byteData(qsizetype idx)
//      const
extern "C" Q_DECL_EXPORT
const QtCbor::ByteData *ritual_ZNK21QCborContainerPrivate8byteDataEx(
    const QCborContainerPrivate *self,
    qsizetype idx) {
  return self->byteData(idx);
}

//  QCborContainerPrivate *QCborContainerPrivate::containerAt(qsizetype idx,
//      QCborValue::Type type) const
extern "C" Q_DECL_EXPORT
QCborContainerPrivate *ritual_ZNK21QCborContainerPrivate11containerAtExN10QCborValue4TypeE(
    const QCborContainerPrivate *self,
    qsizetype idx,
    QCborValue::Type type) {
  return self->containerAt(idx, type);
}

//  void QCborContainerPrivate::append(QtCbor::Undefined a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate6appendEN6QtCbor9UndefinedE(
    QCborContainerPrivate *self,
    const QtCbor::Undefined *a0) {
  self->append(*a0);
}

//  void QCborContainerPrivate::append(qint64 value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate6appendEx(
    QCborContainerPrivate *self,
    qint64 value) {
  self->append(value);
}

//  void QCborContainerPrivate::append(QCborTag tag)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate6appendE8QCborTag(
    QCborContainerPrivate *self,
    QCborTag tag) {
  self->append(tag);
}

//  void QCborContainerPrivate::appendByteData(const char *data, qsizetype
//      len, QCborValue::Type type, QtCbor::Element::ValueFlags extraFlags)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate14appendByteDataEPKcxN10QCborValue4TypeE6QFlagsIN6QtCbor7Element9ValueFlagEE(
    QCborContainerPrivate *self,
    const char *data,
    qsizetype len,
    QCborValue::Type type,
    int extraFlags) {
  self->appendByteData(
      data,
      len,
      type,
      QFlags<QtCbor::Element::ValueFlag>::fromInt(extraFlags));
}

//  void QCborContainerPrivate::appendAsciiString(const char *str, qsizetype
//      len)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate17appendAsciiStringEPKcx(
    QCborContainerPrivate *self,
    const char *str,
    qsizetype len) {
  self->appendAsciiString(str, len);
}

//  void QCborContainerPrivate::appendUtf8String(const char *str, qsizetype
//      len)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate16appendUtf8StringEPKcx(
    QCborContainerPrivate *self,
    const char *str,
    qsizetype len) {
  self->appendUtf8String(str, len);
}

//  void QCborContainerPrivate::append(QLatin1StringView s)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate6appendE13QLatin1String(
    QCborContainerPrivate *self,
    const QLatin1String *s) {
  self->append(*s);
}

//  void QCborContainerPrivate::appendNonAsciiString(QStringView s)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate20appendNonAsciiStringE11QStringView(
    QCborContainerPrivate *self,
    const QString *s) {
  self->appendNonAsciiString(QStringView(*s));
}

//  QByteArray QCborContainerPrivate::byteArrayAt(qsizetype idx) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK21QCborContainerPrivate11byteArrayAtEx(
    const QCborContainerPrivate *self,
    qsizetype idx) {
  return new QByteArray(self->byteArrayAt(idx));
}

//  QString QCborContainerPrivate::stringAt(qsizetype idx) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QCborContainerPrivate8stringAtEx(
    const QCborContainerPrivate *self,
    qsizetype idx) {
  return new QString(self->stringAt(idx));
}

//  QAnyStringView QCborContainerPrivate::anyStringViewAt(qsizetype idx)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QCborContainerPrivate15anyStringViewAtEx(
    const QCborContainerPrivate *self,
    qsizetype idx) {
  return new QString(self->anyStringViewAt(idx).toString());
}

//  void QCborContainerPrivate::resetValue(QCborValue &v)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCborContainerPrivate10resetValueER10QCborValue(
    QCborValue *v) {
  QCborContainerPrivate::resetValue(*v);
}

//  QCborValue QCborContainerPrivate::makeValue(QCborValue::Type type, qint64
//      n, QCborContainerPrivate *d, ContainerDisposition disp)
extern "C" Q_DECL_EXPORT
QCborValue *ritual_ZN21QCborContainerPrivate9makeValueEN10QCborValue4TypeExPS_NS_20ContainerDispositionE(
    QCborValue::Type type,
    qint64 n,
    QCborContainerPrivate *d,
    QCborContainerPrivate::ContainerDisposition disp) {
  return new QCborValue(QCborContainerPrivate::makeValue(type, n, d, disp));
}

//  QCborValue QCborContainerPrivate::valueAt(qsizetype idx) const
extern "C" Q_DECL_EXPORT
QCborValue *ritual_ZNK21QCborContainerPrivate7valueAtEx(
    const QCborContainerPrivate *self,
    qsizetype idx) {
  return new QCborValue(self->valueAt(idx));
}

//  QtCbor::Element QCborContainerPrivate::elementFromValue(const QCborValue
//      &value)
extern "C" Q_DECL_EXPORT
QtCbor::Element *ritual_ZN21QCborContainerPrivate16elementFromValueERK10QCborValue(
    const QCborValue *value) {
  return new QtCbor::Element(
      QCborContainerPrivate::elementFromValue(
          *value));
}

//  template <typename KeyType> QCborValueConstRef
//      QCborContainerPrivate::findCborMapKey<qint64>(
//      qint64 key)
extern "C" Q_DECL_EXPORT
QCborValueConstRef *ritual_ZN21QCborContainerPrivate14findCborMapKeyIxEE18QCborValueConstRefT_(
    QCborContainerPrivate *self,
    qint64 key) {
  return new QCborValueConstRef(
      self->findCborMapKey<qint64>(key));
}

//  template <typename KeyType> static QCborValue
//      QCborContainerPrivate::findCborMapKey<qint64>(
//      const QCborValue &self, qint64 key)
extern "C" Q_DECL_EXPORT
QCborValue *ritual_ZN21QCborContainerPrivate14findCborMapKeyIxEE10QCborValueRKS1_T_(
    const QCborValue *self,
    qint64 key) {
  return new QCborValue(
      QCborContainerPrivate::findCborMapKey<qint64>(*self, key));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QByteArray QCborContainerPrivate::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QCborContainerPrivate4data(
    QCborContainerPrivate *self) {
  return &self->data;
}

//  writes the data member QByteArray QCborContainerPrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_21QCborContainerPrivate4data(
    QCborContainerPrivate *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QList<QtCbor::Element>
//      QCborContainerPrivate::elements
extern "C" Q_DECL_EXPORT
QList<QtCbor::Element> *ritual_get_21QCborContainerPrivate8elements(
    QCborContainerPrivate *self) {
  return &self->elements;
}

//  writes the data member QList<QtCbor::Element>
//      QCborContainerPrivate::elements
extern "C" Q_DECL_EXPORT
void ritual_set_21QCborContainerPrivate8elements(
    QCborContainerPrivate *self,
    const QList<QtCbor::Element> *value) {
  self->elements = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int QCborContainerPrivate::compareUtf8(const QtCbor::ByteData *b,
//      QStringView s)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QCborContainerPrivate11compareUtf8EPKN6QtCbor8ByteDataE11QStringView(
    const QtCbor::ByteData *b,
    const QString *s) {
  return QCborContainerPrivate::compareUtf8(b, QStringView(*s));
}
