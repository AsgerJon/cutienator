//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcurveglyphatlas_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcurveglyphatlas_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QSGCurveGlyphAtlas::Glyph::Glyph()
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas::Glyph *ritual_ZN18QSGCurveGlyphAtlas5GlyphC1Ev() {
  return new QSGCurveGlyphAtlas::Glyph();
}

//  reads the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::vertices
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph8vertices(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->vertices;
}

//  writes the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::vertices
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph8vertices(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->vertices = *value;
}

//  reads the data member QList<QVector3D> QSGCurveGlyphAtlas::Glyph::uvs
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_18QSGCurveGlyphAtlas5Glyph3uvs(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->uvs;
}

//  writes the data member QList<QVector3D> QSGCurveGlyphAtlas::Glyph::uvs
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph3uvs(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector3D> *value) {
  self->uvs = *value;
}

//  reads the data member QList<QVector2D> QSGCurveGlyphAtlas::Glyph::normals
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph7normals(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->normals;
}

//  writes the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::normals
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph7normals(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->normals = *value;
}

//  reads the data member QList<QVector2D> QSGCurveGlyphAtlas::Glyph::duvdx
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph5duvdx(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->duvdx;
}

//  writes the data member QList<QVector2D> QSGCurveGlyphAtlas::Glyph::duvdx
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph5duvdx(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->duvdx = *value;
}

//  reads the data member QList<QVector2D> QSGCurveGlyphAtlas::Glyph::duvdy
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph5duvdy(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->duvdy;
}

//  writes the data member QList<QVector2D> QSGCurveGlyphAtlas::Glyph::duvdy
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph5duvdy(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->duvdy = *value;
}

//  reads the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::strokeVertices
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph14strokeVertices(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->strokeVertices;
}

//  writes the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::strokeVertices
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph14strokeVertices(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->strokeVertices = *value;
}

//  reads the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::strokeUvs
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph9strokeUvs(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->strokeUvs;
}

//  writes the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::strokeUvs
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph9strokeUvs(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->strokeUvs = *value;
}

//  reads the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::strokeNormals
extern "C" Q_DECL_EXPORT
QList<QVector2D> *ritual_get_18QSGCurveGlyphAtlas5Glyph13strokeNormals(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->strokeNormals;
}

//  writes the data member QList<QVector2D>
//      QSGCurveGlyphAtlas::Glyph::strokeNormals
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph13strokeNormals(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<QVector2D> *value) {
  self->strokeNormals = *value;
}

//  reads the data member QList<bool>
//      QSGCurveGlyphAtlas::Glyph::strokeElementIsLine
extern "C" Q_DECL_EXPORT
QList<bool> *ritual_get_18QSGCurveGlyphAtlas5Glyph19strokeElementIsLine(
    QSGCurveGlyphAtlas::Glyph *self) {
  return &self->strokeElementIsLine;
}

//  writes the data member QList<bool>
//      QSGCurveGlyphAtlas::Glyph::strokeElementIsLine
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGCurveGlyphAtlas5Glyph19strokeElementIsLine(
    QSGCurveGlyphAtlas::Glyph *self,
    const QList<bool> *value) {
  self->strokeElementIsLine = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGCurveGlyphAtlas::Glyph::~Glyph()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGCurveGlyphAtlas5GlyphD1Ev(
    QSGCurveGlyphAtlas::Glyph *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGCurveGlyphAtlas::Glyph, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGCurveGlyphAtlas_Glyph() {
  return new QMetaType(QMetaType::fromType<QSGCurveGlyphAtlas::Glyph>());
}
