//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dscene_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/q3dscene_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Q3DSceneChangeBitField::Q3DSceneChangeBitField()
extern "C" Q_DECL_EXPORT
Q3DSceneChangeBitField *ritual_ZN22Q3DSceneChangeBitFieldC1Ev() {
  return new Q3DSceneChangeBitField();
}

//  Q3DSceneChangeBitField::~Q3DSceneChangeBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN22Q3DSceneChangeBitFieldD1Ev(Q3DSceneChangeBitField *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Q3DSceneChangeBitField::Q3DSceneChangeBitField(const
//      Q3DSceneChangeBitField &other)
extern "C" Q_DECL_EXPORT
Q3DSceneChangeBitField *ritual_ZN22Q3DSceneChangeBitFieldC1ERKS_(
    const Q3DSceneChangeBitField *other) {
  return new Q3DSceneChangeBitField(*other);
}

//  reads the data member bool Q3DSceneChangeBitField::viewportChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField15viewportChanged(
    Q3DSceneChangeBitField *self) {
  return self->viewportChanged;
}

//  writes the data member bool Q3DSceneChangeBitField::viewportChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField15viewportChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->viewportChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::primarySubViewportChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField25primarySubViewportChanged(
    Q3DSceneChangeBitField *self) {
  return self->primarySubViewportChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::primarySubViewportChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField25primarySubViewportChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->primarySubViewportChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::secondarySubViewportChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField27secondarySubViewportChanged(
    Q3DSceneChangeBitField *self) {
  return self->secondarySubViewportChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::secondarySubViewportChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField27secondarySubViewportChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->secondarySubViewportChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::subViewportOrderChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField23subViewportOrderChanged(
    Q3DSceneChangeBitField *self) {
  return self->subViewportOrderChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::subViewportOrderChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField23subViewportOrderChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->subViewportOrderChanged = value;
}

//  reads the data member bool Q3DSceneChangeBitField::cameraChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField13cameraChanged(
    Q3DSceneChangeBitField *self) {
  return self->cameraChanged;
}

//  writes the data member bool Q3DSceneChangeBitField::cameraChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField13cameraChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->cameraChanged = value;
}

//  reads the data member bool Q3DSceneChangeBitField::lightChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField12lightChanged(
    Q3DSceneChangeBitField *self) {
  return self->lightChanged;
}

//  writes the data member bool Q3DSceneChangeBitField::lightChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField12lightChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->lightChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::slicingActivatedChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField23slicingActivatedChanged(
    Q3DSceneChangeBitField *self) {
  return self->slicingActivatedChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::slicingActivatedChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField23slicingActivatedChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->slicingActivatedChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::devicePixelRatioChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField23devicePixelRatioChanged(
    Q3DSceneChangeBitField *self) {
  return self->devicePixelRatioChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::devicePixelRatioChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField23devicePixelRatioChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->devicePixelRatioChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::selectionQueryPositionChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField29selectionQueryPositionChanged(
    Q3DSceneChangeBitField *self) {
  return self->selectionQueryPositionChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::selectionQueryPositionChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField29selectionQueryPositionChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->selectionQueryPositionChanged = value;
}

//  reads the data member bool
//      Q3DSceneChangeBitField::graphPositionQueryPositionChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField33graphPositionQueryPositionChanged(
    Q3DSceneChangeBitField *self) {
  return self->graphPositionQueryPositionChanged;
}

//  writes the data member bool
//      Q3DSceneChangeBitField::graphPositionQueryPositionChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField33graphPositionQueryPositionChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->graphPositionQueryPositionChanged = value;
}

//  reads the data member bool Q3DSceneChangeBitField::windowSizeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_22Q3DSceneChangeBitField17windowSizeChanged(
    Q3DSceneChangeBitField *self) {
  return self->windowSizeChanged;
}

//  writes the data member bool Q3DSceneChangeBitField::windowSizeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22Q3DSceneChangeBitField17windowSizeChanged(
    Q3DSceneChangeBitField *self,
    bool value) {
  self->windowSizeChanged = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Q3DSceneChangeBitField, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DSceneChangeBitField() {
  return new QMetaType(QMetaType::fromType<Q3DSceneChangeBitField>());
}
