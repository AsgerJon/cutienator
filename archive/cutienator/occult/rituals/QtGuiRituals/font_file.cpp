//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfreetypefontdatabase_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(freetype)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfreetypefontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  FontFile::~FontFile()
extern "C" Q_DECL_EXPORT
void ritual_ZN8FontFileD1Ev(FontFile *self) {
  delete self;
}

#endif  // QT_CONFIG(freetype)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(freetype)
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  FontFile::FontFile()
extern "C" Q_DECL_EXPORT
FontFile *ritual_ZN8FontFileC1Ev() {
  return new FontFile();
}

//  FontFile::FontFile(const FontFile &other)
extern "C" Q_DECL_EXPORT
FontFile *ritual_ZN8FontFileC1ERKS_(const FontFile *other) {
  return new FontFile(*other);
}

//  reads the data member QString FontFile::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_8FontFile8fileName(FontFile *self) {
  return new QString(self->fileName);
}

//  writes the data member QString FontFile::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_8FontFile8fileName(FontFile *self, const QString *value) {
  self->fileName = *value;
}

//  reads the data member int FontFile::indexValue
extern "C" Q_DECL_EXPORT
int ritual_get_8FontFile10indexValue(FontFile *self) {
  return self->indexValue;
}

//  writes the data member int FontFile::indexValue
extern "C" Q_DECL_EXPORT
void ritual_set_8FontFile10indexValue(FontFile *self, int value) {
  self->indexValue = value;
}

//  reads the data member int FontFile::instanceIndex
extern "C" Q_DECL_EXPORT
int ritual_get_8FontFile13instanceIndex(FontFile *self) {
  return self->instanceIndex;
}

//  writes the data member int FontFile::instanceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_8FontFile13instanceIndex(FontFile *self, int value) {
  self->instanceIndex = value;
}

//  reads the data member const QByteArray FontFile::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8FontFile4data(FontFile *self) {
  return new QByteArray(self->data);
}

#endif  // QT_CONFIG(freetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(freetype)

//  the QMetaType of FontFile, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_FontFile() {
  return new QMetaType(QMetaType::fromType<FontFile>());
}

#endif  // QT_CONFIG(freetype)
