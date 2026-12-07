//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qsimplecodec_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore5Compat/qcore5global.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qsimplecodec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qsimplecodec_p.h>
#include <QtCore/qlist.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt5compat/src/core5/codecs/qsimplecodec.cpp, line 576, as _ZN16QSimpleTextCodecD1Ev
inline QSimpleTextCodec::~QSimpleTextCodec()
{
    delete reverseMap.loadAcquire();
}
//  -----------------------------------------------------------------------

//  A QSimpleTextCodec that Python can take functions over in. Every QSimpleTextCodec
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(textcodec)
typedef QString * (*CuteQSimpleTextCodecCall0)(const void *, const char *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQSimpleTextCodecCall1)(const void *, const QChar *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQSimpleTextCodecCall2)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QList<QByteArray> * (*CuteQSimpleTextCodecCall3)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef int (*CuteQSimpleTextCodecCall4)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
class CuteQSimpleTextCodec : public QSimpleTextCodec {
public:
  using QSimpleTextCodec::QSimpleTextCodec;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec16convertToUnicodeEPKciPN20QStringConverterBase5StateE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec4nameEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec7aliasesEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec7mibEnumEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
    return false;
  }

#if QT_CONFIG(textcodec)
  //  QString QSimpleTextCodec::convertToUnicode(const char *a0, int a1,
  //      ConverterState *a2) const
  QString convertToUnicode(
      const char *a0,
      int a1,
      QTextCodec::ConverterState *a2) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSimpleTextCodecCall0 cuteCall = reinterpret_cast<CuteQSimpleTextCodecCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSimpleTextCodec::convertToUnicode(a0, a1, a2);
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QByteArray QSimpleTextCodec::convertFromUnicode(const QChar *a0, int
  //      a1, ConverterState *a2) const
  QByteArray convertFromUnicode(
      const QChar *a0,
      int a1,
      QTextCodec::ConverterState *a2) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSimpleTextCodecCall1 cuteCall = reinterpret_cast<CuteQSimpleTextCodecCall1>(taken[1]);
      const QByteArray * cuteGiven = cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSimpleTextCodec::convertFromUnicode(a0, a1, a2);
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QByteArray QSimpleTextCodec::name() const
  QByteArray name() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSimpleTextCodecCall2 cuteCall = reinterpret_cast<CuteQSimpleTextCodecCall2>(taken[2]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSimpleTextCodec::name();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QList<QByteArray> QSimpleTextCodec::aliases() const
  QList<QByteArray> aliases() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSimpleTextCodecCall3 cuteCall = reinterpret_cast<CuteQSimpleTextCodecCall3>(taken[3]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSimpleTextCodec::aliases();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  int QSimpleTextCodec::mibEnum() const
  int mibEnum() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSimpleTextCodecCall4 cuteCall = reinterpret_cast<CuteQSimpleTextCodecCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSimpleTextCodec::mibEnum();
  }
#endif  // QT_CONFIG(textcodec)
};

//  QSimpleTextCodec::~QSimpleTextCodec()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSimpleTextCodecD1Ev(QSimpleTextCodec *self) {
  delete self;
}

//  QString QSimpleTextCodec::convertToUnicode(const char *a0, int a1,
//      ConverterState *a2) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QSimpleTextCodec16convertToUnicodeEPKciPN20QStringConverterBase5StateE(
    const QSimpleTextCodec *self,
    const char *a0,
    int a1,
    QTextCodec::ConverterState *a2) {
  return new QString(self->convertToUnicode(a0, a1, a2));
}

//  QByteArray QSimpleTextCodec::convertFromUnicode(const QChar *a0, int a1,
//      ConverterState *a2) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK16QSimpleTextCodec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE(
    const QSimpleTextCodec *self,
    const QChar *a0,
    int a1,
    QTextCodec::ConverterState *a2) {
  return new QByteArray(self->convertFromUnicode(a0, a1, a2));
}

//  QByteArray QSimpleTextCodec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK16QSimpleTextCodec4nameEv(
    const QSimpleTextCodec *self) {
  return new QByteArray(self->name());
}

//  QList<QByteArray> QSimpleTextCodec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK16QSimpleTextCodec7aliasesEv(
    const QSimpleTextCodec *self) {
  return new QList<QByteArray>(self->aliases());
}

//  int QSimpleTextCodec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QSimpleTextCodec7mibEnumEv(const QSimpleTextCodec *self) {
  return self->mibEnum();
}

//  a Python function taken by a CuteQSimpleTextCodec, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSimpleTextCodec(
    QSimpleTextCodec *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSimpleTextCodec *>(self)->take(key, call);
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  reads the data member int QSimpleTextCodec::forwardIndex
extern "C" Q_DECL_EXPORT
int ritual_get_16QSimpleTextCodec12forwardIndex(QSimpleTextCodec *self) {
  return self->forwardIndex;
}

//  writes the data member int QSimpleTextCodec::forwardIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QSimpleTextCodec12forwardIndex(
    QSimpleTextCodec *self,
    int value) {
  self->forwardIndex = value;
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  the QMetaType of QSimpleTextCodec, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSimpleTextCodec() {
  return new QMetaType(QMetaType::fromType<QSimpleTextCodec>());
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)
