//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h, Qt
//  6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-07: 'ritual_meta_type_QSSGModelHelpers' taken
//  out, which the finishing class run of 2026-12-07 added (MetaTypeExpert):
//  the linker refuses the QMetaType Qt's template 'QMetaType::fromType'
//  makes of QSSGModelHelpers, as it needs
//  'QSSGModelHelpers::QSSGModelHelpers()', which no library of Qt offers,
//  and refuses it at no ritual alone, so Summon left the whole file out. A
//  retake adds it again; take it out again by hand.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>

//  void QSSGModelHelpers::setModelMaterials(const QSSGFrameData &frameData,
//      QSSGRenderablesId renderablesId, QSSGNodeId model, MaterialList
//      materials)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGModelHelpers17setModelMaterialsERK13QSSGFrameData17QSSGRenderablesId10QSSGNodeId5QListI14QSSGResourceIdE(
    const QSSGFrameData *frameData,
    QSSGRenderablesId renderablesId,
    QSSGNodeId model,
    const QSSGModelHelpers::MaterialList *materials) {
  QSSGModelHelpers::setModelMaterials(
      *frameData,
      renderablesId,
      model,
      *materials);
}

//  void QSSGModelHelpers::setModelMaterials(const QSSGFrameData &frameData,
//      QSSGRenderablesId renderablesId, MaterialList materials)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGModelHelpers17setModelMaterialsERK13QSSGFrameData17QSSGRenderablesId5QListI14QSSGResourceIdE(
    const QSSGFrameData *frameData,
    QSSGRenderablesId renderablesId,
    const QSSGModelHelpers::MaterialList *materials) {
  QSSGModelHelpers::setModelMaterials(*frameData, renderablesId, *materials);
}

//  QMatrix4x4 QSSGModelHelpers::getGlobalTransform(const QSSGFrameData
//      &frameData, QSSGNodeId model, QSSGPrepContextId prepId)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZN16QSSGModelHelpers18getGlobalTransformERK13QSSGFrameData10QSSGNodeId17QSSGPrepContextId(
    const QSSGFrameData *frameData,
    QSSGNodeId model,
    QSSGPrepContextId prepId) {
  return new QMatrix4x4(
      QSSGModelHelpers::getGlobalTransform(
          *frameData,
          model,
          prepId));
}

//  QMatrix4x4 QSSGModelHelpers::getLocalTransform(const QSSGFrameData
//      &frameData, QSSGNodeId model)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZN16QSSGModelHelpers17getLocalTransformERK13QSSGFrameData10QSSGNodeId(
    const QSSGFrameData *frameData,
    QSSGNodeId model) {
  return new QMatrix4x4(
      QSSGModelHelpers::getLocalTransform(
          *frameData,
          model));
}

//  float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData &frameData,
//      QSSGNodeId model)
extern "C" Q_DECL_EXPORT
float ritual_ZN16QSSGModelHelpers16getGlobalOpacityERK13QSSGFrameData10QSSGNodeId(
    const QSSGFrameData *frameData,
    QSSGNodeId model) {
  return QSSGModelHelpers::getGlobalOpacity(*frameData, model);
}

//  float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData &frameData,
//      QSSGNodeId model, QSSGPrepContextId prepId)
extern "C" Q_DECL_EXPORT
float ritual_ZN16QSSGModelHelpers16getGlobalOpacityERK13QSSGFrameData10QSSGNodeId17QSSGPrepContextId(
    const QSSGFrameData *frameData,
    QSSGNodeId model,
    QSSGPrepContextId prepId) {
  return QSSGModelHelpers::getGlobalOpacity(*frameData, model, prepId);
}

//  float QSSGModelHelpers::getLocalOpacity(const QSSGFrameData &frameData,
//      QSSGNodeId model)
extern "C" Q_DECL_EXPORT
float ritual_ZN16QSSGModelHelpers15getLocalOpacityERK13QSSGFrameData10QSSGNodeId(
    const QSSGFrameData *frameData,
    QSSGNodeId model) {
  return QSSGModelHelpers::getLocalOpacity(*frameData, model);
}

//  void QSSGModelHelpers::setGlobalTransform(const QSSGFrameData &frameData,
//      QSSGRenderablesId prepId, QSSGNodeId model, const QMatrix4x4
//      &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGModelHelpers18setGlobalTransformERK13QSSGFrameData17QSSGRenderablesId10QSSGNodeIdRK10QMatrix4x4(
    const QSSGFrameData *frameData,
    QSSGRenderablesId prepId,
    QSSGNodeId model,
    const QMatrix4x4 *transform) {
  QSSGModelHelpers::setGlobalTransform(
      *frameData,
      prepId,
      model,
      *transform);
}

//  void QSSGModelHelpers::setGlobalOpacity(const QSSGFrameData &frameData,
//      QSSGRenderablesId renderablesId, QSSGNodeId model, float opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGModelHelpers16setGlobalOpacityERK13QSSGFrameData17QSSGRenderablesId10QSSGNodeIdf(
    const QSSGFrameData *frameData,
    QSSGRenderablesId renderablesId,
    QSSGNodeId model,
    float opacity) {
  QSSGModelHelpers::setGlobalOpacity(
      *frameData,
      renderablesId,
      model,
      opacity);
}

//  QSSGModelHelpers::~QSSGModelHelpers()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGModelHelpersD1Ev(QSSGModelHelpers *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGModelHelpers::QSSGModelHelpers(const QSSGModelHelpers &other)
extern "C" Q_DECL_EXPORT
QSSGModelHelpers *ritual_ZN16QSSGModelHelpersC1ERKS_(
    const QSSGModelHelpers *other) {
  return new QSSGModelHelpers(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>
