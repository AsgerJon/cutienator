//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontEngine::FaceId::FaceId()
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_ZN11QFontEngine6FaceIdC1Ev() {
  return new QFontEngine::FaceId();
}

//  QFontEngine::FaceId::~FaceId()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine6FaceIdD1Ev(QFontEngine::FaceId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QFontEngine::FaceId::FaceId(const QFontEngine::FaceId &other)
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_ZN11QFontEngine6FaceIdC1ERKS0_(
    const QFontEngine::FaceId *other) {
  return new QFontEngine::FaceId(*other);
}

//  reads the data member QByteArray QFontEngine::FaceId::filename
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QFontEngine6FaceId8filename(
    QFontEngine::FaceId *self) {
  return &self->filename;
}

//  writes the data member QByteArray QFontEngine::FaceId::filename
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6FaceId8filename(
    QFontEngine::FaceId *self,
    const QByteArray *value) {
  self->filename = *value;
}

//  reads the data member QByteArray QFontEngine::FaceId::uuid
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QFontEngine6FaceId4uuid(QFontEngine::FaceId *self) {
  return &self->uuid;
}

//  writes the data member QByteArray QFontEngine::FaceId::uuid
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6FaceId4uuid(
    QFontEngine::FaceId *self,
    const QByteArray *value) {
  self->uuid = *value;
}

//  reads the data member int QFontEngine::FaceId::index
extern "C" Q_DECL_EXPORT
int ritual_get_11QFontEngine6FaceId5index(QFontEngine::FaceId *self) {
  return self->index;
}

//  writes the data member int QFontEngine::FaceId::index
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6FaceId5index(
    QFontEngine::FaceId *self,
    int value) {
  self->index = value;
}

//  reads the data member int QFontEngine::FaceId::instanceIndex
extern "C" Q_DECL_EXPORT
int ritual_get_11QFontEngine6FaceId13instanceIndex(
    QFontEngine::FaceId *self) {
  return self->instanceIndex;
}

//  writes the data member int QFontEngine::FaceId::instanceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6FaceId13instanceIndex(
    QFontEngine::FaceId *self,
    int value) {
  self->instanceIndex = value;
}

//  reads the data member int QFontEngine::FaceId::encoding
extern "C" Q_DECL_EXPORT
int ritual_get_11QFontEngine6FaceId8encoding(QFontEngine::FaceId *self) {
  return self->encoding;
}

//  writes the data member int QFontEngine::FaceId::encoding
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6FaceId8encoding(
    QFontEngine::FaceId *self,
    int value) {
  self->encoding = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::FaceId, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_FaceId() {
  return new QMetaType(QMetaType::fromType<QFontEngine::FaceId>());
}
