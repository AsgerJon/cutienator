//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickScene
//  2D/6.12.0/Qt3DQuickScene2D/private/qt3dquickscene2dnodefactory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickScene2D/private/qt3dquickscene2d_global_p.h>
#include <Qt3DQuickScene2D/Qt3DQuickScene2D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/private/qt3dquickscene2dnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/private/qt3dquickscene2dnodefactory_p.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <QtCore/qcoreapplication.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dscene2d/qt3dquickscene2dnodefactory.cpp, line 21, as _ZN10Qt3DRender23QuickScene2DNodeFactory12registerTypeEPKcS2_ii
namespace Qt3DRender {
inline void QuickScene2DNodeFactory::registerType(const char *className, const char *quickName,
                                           int major, int minor)
{
    m_types.insert(className, Type(quickName, major, minor));
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  Qt3DCore::QNode *Qt3DRender::QuickScene2DNodeFactory::createNode(const
//      char *type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZN10Qt3DRender23QuickScene2DNodeFactory10createNodeEPKc(
    Qt3DRender::QuickScene2DNodeFactory *self,
    const char *type) {
  return self->createNode(type);
}

//  void Qt3DRender::QuickScene2DNodeFactory::registerType(const char
//      *className, const char *quickName, int major, int minor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QuickScene2DNodeFactory12registerTypeEPKcS2_ii(
    Qt3DRender::QuickScene2DNodeFactory *self,
    const char *className,
    const char *quickName,
    int major,
    int minor) {
  self->registerType(className, quickName, major, minor);
}

//  Qt3DRender::QuickScene2DNodeFactory::~QuickScene2DNodeFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QuickScene2DNodeFactoryD1Ev(
    Qt3DRender::QuickScene2DNodeFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dscene2d/qt3dquickscene2dnodefactory.cpp, line 27, as _ZN10Qt3DRender23QuickScene2DNodeFactory10createNodeEPKc
namespace Qt3DRender {
inline Qt3DCore::QNode *QuickScene2DNodeFactory::createNode(const char *type)
{
    if (!m_types.contains(type))
        return nullptr;

    Type &typeInfo(m_types[type]);

    if (!typeInfo.resolved) {
        typeInfo.resolved = true;
        typeInfo.t = QQmlMetaType::qmlType(QString::fromLatin1(typeInfo.quickName), QTypeRevision::fromVersion(typeInfo.version.first, typeInfo.version.second));
    }

    return typeInfo.t.isValid() ? qobject_cast<Qt3DCore::QNode *>(typeInfo.t.create()) : nullptr;
}
}  // namespace Qt3DRender

//  -----------------------------------------------------------------------

//  Qt3DRender::QuickScene2DNodeFactory::QuickScene2DNodeFactory()
extern "C" Q_DECL_EXPORT
Qt3DRender::QuickScene2DNodeFactory *ritual_ZN10Qt3DRender23QuickScene2DNodeFactoryC1Ev() {
  return new Qt3DRender::QuickScene2DNodeFactory();
}

//  Qt3DRender::QuickScene2DNodeFactory::QuickScene2DNodeFactory(const
//      Qt3DRender::QuickScene2DNodeFactory &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QuickScene2DNodeFactory *ritual_ZN10Qt3DRender23QuickScene2DNodeFactoryC1ERKS0_(
    const Qt3DRender::QuickScene2DNodeFactory *other) {
  return new Qt3DRender::QuickScene2DNodeFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QuickScene2DNodeFactory, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QuickScene2DNodeFactory() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QuickScene2DNodeFactory>());
}
