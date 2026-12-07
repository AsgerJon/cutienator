//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QString QXmlStream::tr(const char *sourceText, const char
//      *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QXmlStream2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(QXmlStream::tr(sourceText, disambiguation, n));
}

//  QXmlStream::~QXmlStream()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QXmlStreamD1Ev(QXmlStream *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)

//  QXmlStream::QXmlStream()
extern "C" Q_DECL_EXPORT
QXmlStream *ritual_ZN10QXmlStreamC1Ev() {
  return new QXmlStream();
}

//  QXmlStream::QXmlStream(const QXmlStream &other)
extern "C" Q_DECL_EXPORT
QXmlStream *ritual_ZN10QXmlStreamC1ERKS_(const QXmlStream *other) {
  return new QXmlStream(*other);
}

#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStream, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStream() {
  return new QMetaType(QMetaType::fromType<QXmlStream>());
}

#endif  // QT_CONFIG(xmlstream)
