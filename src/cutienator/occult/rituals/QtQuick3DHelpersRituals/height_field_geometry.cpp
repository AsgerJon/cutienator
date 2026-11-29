//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/heightfieldgeometry_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/heightfieldgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtGui/qvectornd.h>

//  const QMetaObject *HeightFieldGeometry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19HeightFieldGeometry10metaObjectEv(
    const HeightFieldGeometry *self) {
  return self->metaObject();
}

//  void *HeightFieldGeometry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19HeightFieldGeometry11qt_metacastEPKc(
    HeightFieldGeometry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int HeightFieldGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19HeightFieldGeometry11qt_metacallEN11QMetaObject4CallEiPPv(
    HeightFieldGeometry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString HeightFieldGeometry::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19HeightFieldGeometry2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(HeightFieldGeometry::tr(s, c, n));
}

//  HeightFieldGeometry::HeightFieldGeometry()
extern "C" Q_DECL_EXPORT
HeightFieldGeometry *ritual_ZN19HeightFieldGeometryC1Ev() {
  return new HeightFieldGeometry();
}

//  const QUrl &HeightFieldGeometry::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK19HeightFieldGeometry6sourceEv(
    const HeightFieldGeometry *self) {
  return new QUrl(self->source());
}

//  void HeightFieldGeometry::setSource(const QUrl &newSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry9setSourceERK4QUrl(
    HeightFieldGeometry *self,
    const QUrl *newSource) {
  self->setSource(*newSource);
}

//  bool HeightFieldGeometry::smoothShading() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19HeightFieldGeometry13smoothShadingEv(
    const HeightFieldGeometry *self) {
  return self->smoothShading();
}

//  void HeightFieldGeometry::setSmoothShading(bool smooth)
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry16setSmoothShadingEb(
    HeightFieldGeometry *self,
    bool smooth) {
  self->setSmoothShading(smooth);
}

//  const QVector3D &HeightFieldGeometry::extents() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK19HeightFieldGeometry7extentsEv(
    const HeightFieldGeometry *self) {
  return new QVector3D(self->extents());
}

//  void HeightFieldGeometry::setExtents(const QVector3D &newExtents)
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry10setExtentsERK9QVector3D(
    HeightFieldGeometry *self,
    const QVector3D *newExtents) {
  self->setExtents(*newExtents);
}

//  void HeightFieldGeometry::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry13sourceChangedEv(
    HeightFieldGeometry *self) {
  self->sourceChanged();
}

//  void HeightFieldGeometry::smoothShadingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry20smoothShadingChangedEv(
    HeightFieldGeometry *self) {
  self->smoothShadingChanged();
}

//  void HeightFieldGeometry::extentsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry14extentsChangedEv(
    HeightFieldGeometry *self) {
  self->extentsChanged();
}

//  void HeightFieldGeometry::updateData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19HeightFieldGeometry10updateDataEv(
    HeightFieldGeometry *self) {
  self->updateData();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVector3D HeightFieldGeometry::m_extents
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19HeightFieldGeometry9m_extents(
    HeightFieldGeometry *self) {
  return &self->m_extents;
}

//  writes the data member QVector3D HeightFieldGeometry::m_extents
extern "C" Q_DECL_EXPORT
void ritual_set_19HeightFieldGeometry9m_extents(
    HeightFieldGeometry *self,
    const QVector3D *value) {
  self->m_extents = *value;
}

//  reads the data member QUrl HeightFieldGeometry::m_heightMapSource
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_19HeightFieldGeometry17m_heightMapSource(
    HeightFieldGeometry *self) {
  return &self->m_heightMapSource;
}

//  writes the data member QUrl HeightFieldGeometry::m_heightMapSource
extern "C" Q_DECL_EXPORT
void ritual_set_19HeightFieldGeometry17m_heightMapSource(
    HeightFieldGeometry *self,
    const QUrl *value) {
  self->m_heightMapSource = *value;
}

//  reads the data member bool HeightFieldGeometry::m_smoothShading
extern "C" Q_DECL_EXPORT
bool ritual_get_19HeightFieldGeometry15m_smoothShading(
    HeightFieldGeometry *self) {
  return self->m_smoothShading;
}

//  writes the data member bool HeightFieldGeometry::m_smoothShading
extern "C" Q_DECL_EXPORT
void ritual_set_19HeightFieldGeometry15m_smoothShading(
    HeightFieldGeometry *self,
    bool value) {
  self->m_smoothShading = value;
}

//  reads the data member bool HeightFieldGeometry::m_extentsSetExplicitly
extern "C" Q_DECL_EXPORT
bool ritual_get_19HeightFieldGeometry22m_extentsSetExplicitly(
    HeightFieldGeometry *self) {
  return self->m_extentsSetExplicitly;
}

//  writes the data member bool HeightFieldGeometry::m_extentsSetExplicitly
extern "C" Q_DECL_EXPORT
void ritual_set_19HeightFieldGeometry22m_extentsSetExplicitly(
    HeightFieldGeometry *self,
    bool value) {
  self->m_extentsSetExplicitly = value;
}
