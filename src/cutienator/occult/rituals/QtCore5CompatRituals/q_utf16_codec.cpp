//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qutfcodec_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore5Compat/qcore5global.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(textcodec)
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qutfcodec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qutfcodec_p.h>
#include <QtCore/qlist.h>
#include <QtCore/qendian.h>
#include <QtCore/qchar.h>
#include <QtCore/private/qsimd_p.h>
#include <QtCore/private/qstringiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 56, as _ZN11QUtf16CodecD1Ev
#if QT_CONFIG(textcodec)
inline QUtf16Codec::~QUtf16Codec()
{
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 81, as _ZNK11QUtf16Codec4nameEv
#if QT_CONFIG(textcodec)
inline QByteArray QUtf16Codec::name() const
{
    return "UTF-16";
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 86, as _ZNK11QUtf16Codec7aliasesEv
#if QT_CONFIG(textcodec)
inline QList<QByteArray> QUtf16Codec::aliases() const
{
    return QList<QByteArray>();
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 76, as _ZNK11QUtf16Codec7mibEnumEv
#if QT_CONFIG(textcodec)
inline int QUtf16Codec::mibEnum() const
{
    return 1015;
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 68, as _ZNK11QUtf16Codec16convertToUnicodeEPKciPN20QStringConverterBase5StateE
#if QT_CONFIG(textcodec)
inline QString QUtf16Codec::convertToUnicode(const char *chars, int len, ConverterState *state) const
{
    ConverterState s(QStringConverter::Flag::Stateless);
    if (!state)
        state = &s;
    return QUtf16::convertToUnicode(QByteArrayView(chars, len), state, e);
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 60, as _ZNK11QUtf16Codec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE
#if QT_CONFIG(textcodec)
inline QByteArray QUtf16Codec::convertFromUnicode(const QChar *uc, int len, ConverterState *state) const
{
    ConverterState s(QStringConverter::Flag::Stateless);
    if (!state)
        state = &s;
    return QUtf16::convertFromUnicode(QStringView(uc, len), state, e);
}
#endif  // QT_CONFIG(textcodec)
//  -----------------------------------------------------------------------

//  A QUtf16Codec that Python can take functions over in. Every QUtf16Codec
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQUtf16CodecCall0)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QList<QByteArray> * (*CuteQUtf16CodecCall1)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef int (*CuteQUtf16CodecCall2)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef QString * (*CuteQUtf16CodecCall3)(const void *, const char *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQUtf16CodecCall4)(const void *, const QChar *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
class CuteQUtf16Codec : public QUtf16Codec {
public:
  using QUtf16Codec::QUtf16Codec;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec4nameEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec7aliasesEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec7mibEnumEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec16convertToUnicodeEPKciPN20QStringConverterBase5StateE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
    return false;
  }

#if QT_CONFIG(textcodec)
  //  QByteArray QUtf16Codec::name() const
  QByteArray name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQUtf16CodecCall0 cuteCall = reinterpret_cast<CuteQUtf16CodecCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUtf16Codec::name();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QList<QByteArray> QUtf16Codec::aliases() const
  QList<QByteArray> aliases() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQUtf16CodecCall1 cuteCall = reinterpret_cast<CuteQUtf16CodecCall1>(taken[1]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUtf16Codec::aliases();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  int QUtf16Codec::mibEnum() const
  int mibEnum() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQUtf16CodecCall2 cuteCall = reinterpret_cast<CuteQUtf16CodecCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QUtf16Codec::mibEnum();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QString QUtf16Codec::convertToUnicode(const char *a0, int a1,
  //      ConverterState *a2) const
  QString convertToUnicode(
      const char *a0,
      int a1,
      QTextCodec::ConverterState *a2) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQUtf16CodecCall3 cuteCall = reinterpret_cast<CuteQUtf16CodecCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QUtf16Codec::convertToUnicode(a0, a1, a2);
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QByteArray QUtf16Codec::convertFromUnicode(const QChar *a0, int a1,
  //      ConverterState *a2) const
  QByteArray convertFromUnicode(
      const QChar *a0,
      int a1,
      QTextCodec::ConverterState *a2) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQUtf16CodecCall4 cuteCall = reinterpret_cast<CuteQUtf16CodecCall4>(taken[4]);
      const QByteArray * cuteGiven = cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUtf16Codec::convertFromUnicode(a0, a1, a2);
  }
#endif  // QT_CONFIG(textcodec)
};

#if QT_CONFIG(textcodec)
//  QUtf16Codec::QUtf16Codec()
extern "C" Q_DECL_EXPORT
QUtf16Codec *ritual_ZN11QUtf16CodecC1Ev() {
  return new CuteQUtf16Codec();
}
#endif  // QT_CONFIG(textcodec)

//  QUtf16Codec::~QUtf16Codec()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QUtf16CodecD1Ev(QUtf16Codec *self) {
  delete self;
}

//  QByteArray QUtf16Codec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QUtf16Codec4nameEv(const QUtf16Codec *self) {
  return new QByteArray(self->name());
}

//  QList<QByteArray> QUtf16Codec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK11QUtf16Codec7aliasesEv(
    const QUtf16Codec *self) {
  return new QList<QByteArray>(self->aliases());
}

//  int QUtf16Codec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QUtf16Codec7mibEnumEv(const QUtf16Codec *self) {
  return self->mibEnum();
}

//  QString QUtf16Codec::convertToUnicode(const char *a0, int a1,
//      ConverterState *a2) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QUtf16Codec16convertToUnicodeEPKciPN20QStringConverterBase5StateE(
    const QUtf16Codec *self,
    const char *a0,
    int a1,
    QTextCodec::ConverterState *a2) {
  return new QString(self->convertToUnicode(a0, a1, a2));
}

//  QByteArray QUtf16Codec::convertFromUnicode(const QChar *a0, int a1,
//      ConverterState *a2) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QUtf16Codec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE(
    const QUtf16Codec *self,
    const QChar *a0,
    int a1,
    QTextCodec::ConverterState *a2) {
  return new QByteArray(self->convertFromUnicode(a0, a1, a2));
}

//  a Python function taken by a CuteQUtf16Codec, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QUtf16Codec(
    QUtf16Codec *self,
    const char *key,
    void *call) {
  return static_cast<CuteQUtf16Codec *>(self)->take(key, call);
}

#if QT_CONFIG(textcodec)
//  QByteArray QUtf16Codec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZNK11QUtf16Codec4nameEv(const QUtf16Codec *self) {
  return new QByteArray(self->QUtf16Codec::name());
}
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
//  int QUtf16Codec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QUtf16Codec7mibEnumEv(const QUtf16Codec *self) {
  return self->QUtf16Codec::mibEnum();
}
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
//  QByteArray QUtf16Codec::convertFromUnicode(const QChar *a0, int a1,
//      ConverterState *a2) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZNK11QUtf16Codec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE(
    const QUtf16Codec *self,
    const QChar *a0,
    int a1,
    QTextCodec::ConverterState *a2) {
  return new QByteArray(self->QUtf16Codec::convertFromUnicode(a0, a1, a2));
}
#endif  // QT_CONFIG(textcodec)

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textcodec)

//  reads the data member DataEndianness QUtf16Codec::e
extern "C" Q_DECL_EXPORT
DataEndianness ritual_get_11QUtf16Codec1e(QUtf16Codec *self) {
  return self->e;
}

//  writes the data member DataEndianness QUtf16Codec::e
extern "C" Q_DECL_EXPORT
void ritual_set_11QUtf16Codec1e(QUtf16Codec *self, DataEndianness value) {
  self->e = value;
}

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
//  QList<QByteArray> QUtf16Codec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK11QUtf16Codec7aliasesEv(
    const QUtf16Codec *self) {
  return new QList<QByteArray>(self->QUtf16Codec::aliases());
}
#endif  // QT_CONFIG(textcodec)

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
//  QString QUtf16Codec::convertToUnicode(const char *a0, int a1,
//      ConverterState *a2) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK11QUtf16Codec16convertToUnicodeEPKciPN20QStringConverterBase5StateE(
    const QUtf16Codec *self,
    const char *a0,
    int a1,
    QTextCodec::ConverterState *a2) {
  return new QString(self->QUtf16Codec::convertToUnicode(a0, a1, a2));
}
#endif  // QT_CONFIG(textcodec)

//  the QMetaType of QUtf16Codec, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUtf16Codec() {
  return new QMetaType(QMetaType::fromType<QUtf16Codec>());
}

#endif  // QT_CONFIG(textcodec)
