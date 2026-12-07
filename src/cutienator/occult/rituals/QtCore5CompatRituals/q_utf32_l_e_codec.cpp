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

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 123, as _ZN11QUtf32CodecD2Ev
#if QT_CONFIG(textcodec)
inline QUtf32Codec::~QUtf32Codec()
{
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 135, as _ZNK11QUtf32Codec16convertToUnicodeEPKciPN20QStringConverterBase5StateE
#if QT_CONFIG(textcodec)
inline QString QUtf32Codec::convertToUnicode(const char *chars, int len, ConverterState *state) const
{
    ConverterState s(QStringConverter::Flag::Stateless);
    if (!state)
        state = &s;
    return QUtf32::convertToUnicode(QByteArrayView(chars, len), state, e);
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 127, as _ZNK11QUtf32Codec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE
#if QT_CONFIG(textcodec)
inline QByteArray QUtf32Codec::convertFromUnicode(const QChar *uc, int len, ConverterState *state) const
{
    ConverterState s(QStringConverter::Flag::Stateless);
    if (!state)
        state = &s;
    return QUtf32::convertFromUnicode(QStringView(uc, len), state, e);
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 180, as _ZNK13QUtf32LECodec4nameEv
#if QT_CONFIG(textcodec)
inline QByteArray QUtf32LECodec::name() const
{
    return "UTF-32LE";
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 185, as _ZNK13QUtf32LECodec7aliasesEv
#if QT_CONFIG(textcodec)
inline QList<QByteArray> QUtf32LECodec::aliases() const
{
    QList<QByteArray> list;
    return list;
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 175, as _ZNK13QUtf32LECodec7mibEnumEv
#if QT_CONFIG(textcodec)
inline int QUtf32LECodec::mibEnum() const
{
    return 1019;
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 148, as _ZNK11QUtf32Codec4nameEv
#if QT_CONFIG(textcodec)
inline QByteArray QUtf32Codec::name() const
{
    return "UTF-32";
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 153, as _ZNK11QUtf32Codec7aliasesEv
#if QT_CONFIG(textcodec)
inline QList<QByteArray> QUtf32Codec::aliases() const
{
    QList<QByteArray> list;
    return list;
}
#endif  // QT_CONFIG(textcodec)

//  from ../qt5compat/src/core5/codecs/qutfcodec.cpp, line 143, as _ZNK11QUtf32Codec7mibEnumEv
#if QT_CONFIG(textcodec)
inline int QUtf32Codec::mibEnum() const
{
    return 1017;
}
#endif  // QT_CONFIG(textcodec)
//  -----------------------------------------------------------------------

//  A QUtf32LECodec that Python can take functions over in. Every QUtf32LECodec
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQUtf32LECodecCall0)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QList<QByteArray> * (*CuteQUtf32LECodecCall1)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef int (*CuteQUtf32LECodecCall2)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef QString * (*CuteQUtf32LECodecCall3)(const void *, const char *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQUtf32LECodecCall4)(const void *, const QChar *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
class CuteQUtf32LECodec : public QUtf32LECodec {
public:
  using QUtf32LECodec::QUtf32LECodec;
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
  //  QByteArray QUtf32LECodec::name() const
  QByteArray name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQUtf32LECodecCall0 cuteCall = reinterpret_cast<CuteQUtf32LECodecCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUtf32LECodec::name();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QList<QByteArray> QUtf32LECodec::aliases() const
  QList<QByteArray> aliases() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQUtf32LECodecCall1 cuteCall = reinterpret_cast<CuteQUtf32LECodecCall1>(taken[1]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUtf32LECodec::aliases();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  int QUtf32LECodec::mibEnum() const
  int mibEnum() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQUtf32LECodecCall2 cuteCall = reinterpret_cast<CuteQUtf32LECodecCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QUtf32LECodec::mibEnum();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QString QUtf32Codec::convertToUnicode(const char *a0, int a1,
  //      ConverterState *a2) const
  QString convertToUnicode(
      const char *a0,
      int a1,
      QTextCodec::ConverterState *a2) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQUtf32LECodecCall3 cuteCall = reinterpret_cast<CuteQUtf32LECodecCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QUtf32Codec::convertToUnicode(a0, a1, a2);
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QByteArray QUtf32Codec::convertFromUnicode(const QChar *a0, int a1,
  //      ConverterState *a2) const
  QByteArray convertFromUnicode(
      const QChar *a0,
      int a1,
      QTextCodec::ConverterState *a2) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQUtf32LECodecCall4 cuteCall = reinterpret_cast<CuteQUtf32LECodecCall4>(taken[4]);
      const QByteArray * cuteGiven = cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QUtf32Codec::convertFromUnicode(a0, a1, a2);
  }
#endif  // QT_CONFIG(textcodec)
};

#if QT_CONFIG(textcodec)
//  QUtf32LECodec::QUtf32LECodec()
extern "C" Q_DECL_EXPORT
QUtf32LECodec *ritual_ZN13QUtf32LECodecC1Ev() {
  return new CuteQUtf32LECodec();
}
#endif  // QT_CONFIG(textcodec)

//  QByteArray QUtf32LECodec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13QUtf32LECodec4nameEv(const QUtf32LECodec *self) {
  return new QByteArray(self->name());
}

//  QList<QByteArray> QUtf32LECodec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK13QUtf32LECodec7aliasesEv(
    const QUtf32LECodec *self) {
  return new QList<QByteArray>(self->aliases());
}

//  int QUtf32LECodec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QUtf32LECodec7mibEnumEv(const QUtf32LECodec *self) {
  return self->mibEnum();
}

//  a Python function taken by a CuteQUtf32LECodec, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QUtf32LECodec(
    QUtf32LECodec *self,
    const char *key,
    void *call) {
  return static_cast<CuteQUtf32LECodec *>(self)->take(key, call);
}

#if QT_CONFIG(textcodec)
//  QByteArray QUtf32LECodec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZNK13QUtf32LECodec4nameEv(const QUtf32LECodec *self) {
  return new QByteArray(self->QUtf32LECodec::name());
}
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
//  int QUtf32LECodec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QUtf32LECodec7mibEnumEv(const QUtf32LECodec *self) {
  return self->QUtf32LECodec::mibEnum();
}
#endif  // QT_CONFIG(textcodec)

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
//  QList<QByteArray> QUtf32LECodec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK13QUtf32LECodec7aliasesEv(
    const QUtf32LECodec *self) {
  return new QList<QByteArray>(self->QUtf32LECodec::aliases());
}
#endif  // QT_CONFIG(textcodec)

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textcodec)

//  the QMetaType of QUtf32LECodec, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUtf32LECodec() {
  return new QMetaType(QMetaType::fromType<QUtf32LECodec>());
}

#endif  // QT_CONFIG(textcodec)
