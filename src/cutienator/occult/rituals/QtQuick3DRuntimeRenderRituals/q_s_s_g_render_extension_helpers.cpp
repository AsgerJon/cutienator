//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h, Qt
//  6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-07:
//  'ritual_meta_type_QSSGRenderExtensionHelpers' taken out, which the
//  finishing class run of 2026-12-07 added (MetaTypeExpert): the linker
//  refuses the QMetaType Qt's template 'QMetaType::fromType' makes of
//  QSSGRenderExtensionHelpers, as it needs
//  'QSSGRenderExtensionHelpers::QSSGRenderExtensionHelpers()', which no
//  library of Qt offers, and refuses it at no ritual alone, so Summon left
//  the whole file out. A retake adds it again; take it out again by hand.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGRenderExtensionHelpers::registerRenderResult(const QSSGFrameData
//      &frameData, QSSGExtensionId extension, QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGRenderExtensionHelpers20registerRenderResultERK13QSSGFrameData15QSSGExtensionIdP11QRhiTexture(
    const QSSGFrameData *frameData,
    QSSGExtensionId extension,
    QRhiTexture *texture) {
  QSSGRenderExtensionHelpers::registerRenderResult(
      *frameData,
      extension,
      texture);
}

//  QSSGRenderExtensionHelpers::~QSSGRenderExtensionHelpers()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGRenderExtensionHelpersD1Ev(
    QSSGRenderExtensionHelpers *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderExtensionHelpers::QSSGRenderExtensionHelpers(const
//      QSSGRenderExtensionHelpers &other)
extern "C" Q_DECL_EXPORT
QSSGRenderExtensionHelpers *ritual_ZN26QSSGRenderExtensionHelpersC1ERKS_(
    const QSSGRenderExtensionHelpers *other) {
  return new QSSGRenderExtensionHelpers(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>
