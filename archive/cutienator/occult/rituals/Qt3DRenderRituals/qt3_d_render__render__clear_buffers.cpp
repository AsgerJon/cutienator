//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/clearbuffers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/clearbuffers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>

//  Qt3DRender::Render::ClearBuffers::ClearBuffers()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ClearBuffers *ritual_ZN10Qt3DRender6Render12ClearBuffersC1Ev() {
  return new Qt3DRender::Render::ClearBuffers();
}

//  QClearBuffers::BufferType Qt3DRender::Render::ClearBuffers::type() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QClearBuffers::BufferType ritual_ZNK10Qt3DRender6Render12ClearBuffers4typeEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return self->type();
}

//  float Qt3DRender::Render::ClearBuffers::clearDepthValue() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render12ClearBuffers15clearDepthValueEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return self->clearDepthValue();
}

//  int Qt3DRender::Render::ClearBuffers::clearStencilValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12ClearBuffers17clearStencilValueEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return self->clearStencilValue();
}

//  Qt3DCore::QNodeId Qt3DRender::Render::ClearBuffers::bufferId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render12ClearBuffers8bufferIdEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return new Qt3DCore::QNodeId(self->bufferId());
}

//  QVector4D Qt3DRender::Render::ClearBuffers::clearColor() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK10Qt3DRender6Render12ClearBuffers10clearColorEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return new QVector4D(self->clearColor());
}

//  QColor Qt3DRender::Render::ClearBuffers::clearColorAsColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK10Qt3DRender6Render12ClearBuffers17clearColorAsColorEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return new QColor(self->clearColorAsColor());
}

//  bool Qt3DRender::Render::ClearBuffers::clearsAllColorBuffers() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12ClearBuffers21clearsAllColorBuffersEv(
    const Qt3DRender::Render::ClearBuffers *self) {
  return self->clearsAllColorBuffers();
}

//  void Qt3DRender::Render::ClearBuffers::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ClearBuffers16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ClearBuffers *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::ClearBuffers::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render12ClearBuffers16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ClearBuffers *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::ClearBuffers::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QClearBuffers::BufferType
//      Qt3DRender::Render::ClearBuffers::m_type
extern "C" Q_DECL_EXPORT
Qt3DRender::QClearBuffers::BufferType ritual_get_10Qt3DRender6Render12ClearBuffers6m_type(
    Qt3DRender::Render::ClearBuffers *self) {
  return self->m_type;
}

//  writes the data member QClearBuffers::BufferType
//      Qt3DRender::Render::ClearBuffers::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ClearBuffers6m_type(
    Qt3DRender::Render::ClearBuffers *self,
    Qt3DRender::QClearBuffers::BufferType value) {
  self->m_type = value;
}

//  reads the data member QColor
//      Qt3DRender::Render::ClearBuffers::m_clearColorAsColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_10Qt3DRender6Render12ClearBuffers19m_clearColorAsColor(
    Qt3DRender::Render::ClearBuffers *self) {
  return &self->m_clearColorAsColor;
}

//  writes the data member QColor
//      Qt3DRender::Render::ClearBuffers::m_clearColorAsColor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ClearBuffers19m_clearColorAsColor(
    Qt3DRender::Render::ClearBuffers *self,
    const QColor *value) {
  self->m_clearColorAsColor = *value;
}

//  reads the data member QVector4D
//      Qt3DRender::Render::ClearBuffers::m_clearColor
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_10Qt3DRender6Render12ClearBuffers12m_clearColor(
    Qt3DRender::Render::ClearBuffers *self) {
  return &self->m_clearColor;
}

//  writes the data member QVector4D
//      Qt3DRender::Render::ClearBuffers::m_clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ClearBuffers12m_clearColor(
    Qt3DRender::Render::ClearBuffers *self,
    const QVector4D *value) {
  self->m_clearColor = *value;
}

//  reads the data member float
//      Qt3DRender::Render::ClearBuffers::m_clearDepthValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render12ClearBuffers17m_clearDepthValue(
    Qt3DRender::Render::ClearBuffers *self) {
  return self->m_clearDepthValue;
}

//  writes the data member float
//      Qt3DRender::Render::ClearBuffers::m_clearDepthValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ClearBuffers17m_clearDepthValue(
    Qt3DRender::Render::ClearBuffers *self,
    float value) {
  self->m_clearDepthValue = value;
}

//  reads the data member int
//      Qt3DRender::Render::ClearBuffers::m_clearStencilValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12ClearBuffers19m_clearStencilValue(
    Qt3DRender::Render::ClearBuffers *self) {
  return self->m_clearStencilValue;
}

//  writes the data member int
//      Qt3DRender::Render::ClearBuffers::m_clearStencilValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ClearBuffers19m_clearStencilValue(
    Qt3DRender::Render::ClearBuffers *self,
    int value) {
  self->m_clearStencilValue = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::ClearBuffers::m_colorBufferId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render12ClearBuffers15m_colorBufferId(
    Qt3DRender::Render::ClearBuffers *self) {
  return &self->m_colorBufferId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::ClearBuffers::m_colorBufferId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ClearBuffers15m_colorBufferId(
    Qt3DRender::Render::ClearBuffers *self,
    const Qt3DCore::QNodeId *value) {
  self->m_colorBufferId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ClearBuffers, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ClearBuffers() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ClearBuffers>());
}
