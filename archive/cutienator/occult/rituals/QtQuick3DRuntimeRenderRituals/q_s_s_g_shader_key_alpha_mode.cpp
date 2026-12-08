//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/QByteArray>

//  QSSGShaderKeyAlphaMode::QSSGShaderKeyAlphaMode(const char *inName)
extern "C" Q_DECL_EXPORT
QSSGShaderKeyAlphaMode *ritual_ZN22QSSGShaderKeyAlphaModeC1EPKc(
    const char *inName) {
  return new QSSGShaderKeyAlphaMode(inName);
}

//  void QSSGShaderKeyAlphaMode::setAlphaMode(QSSGDataRef<quint32> inKeySet,
//      QSSGRenderDefaultMaterial::MaterialAlphaMode inMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGShaderKeyAlphaMode12setAlphaModeE11QSSGDataRefIjEN25QSSGRenderDefaultMaterial17MaterialAlphaModeE(
    QSSGShaderKeyAlphaMode *self,
    const QSSGDataRef<quint32> *inKeySet,
    QSSGRenderDefaultMaterial::MaterialAlphaMode inMode) {
  self->setAlphaMode(*inKeySet, inMode);
}

//  QSSGRenderDefaultMaterial::MaterialAlphaMode
//      QSSGShaderKeyAlphaMode::getAlphaMode(QSSGDataView<quint32> inKeySet)
//      const
extern "C" Q_DECL_EXPORT
QSSGRenderDefaultMaterial::MaterialAlphaMode ritual_ZNK22QSSGShaderKeyAlphaMode12getAlphaModeE12QSSGDataViewIjE(
    const QSSGShaderKeyAlphaMode *self,
    const QSSGDataView<quint32> *inKeySet) {
  return self->getAlphaMode(*inKeySet);
}

//  void QSSGShaderKeyAlphaMode::toString(QByteArray &ioStr,
//      QSSGDataView<quint32> inKeySet) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QSSGShaderKeyAlphaMode8toStringER10QByteArray12QSSGDataViewIjE(
    const QSSGShaderKeyAlphaMode *self,
    QByteArray *ioStr,
    const QSSGDataView<quint32> *inKeySet) {
  self->toString(*ioStr, *inKeySet);
}

//  void QSSGShaderKeyAlphaMode::fromString(const QByteArray &ioStr,
//      QSSGDataRef<quint32> inKeySet)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGShaderKeyAlphaMode10fromStringERK10QByteArray11QSSGDataRefIjE(
    QSSGShaderKeyAlphaMode *self,
    const QByteArray *ioStr,
    const QSSGDataRef<quint32> *inKeySet) {
  self->fromString(*ioStr, *inKeySet);
}

//  QSSGShaderKeyAlphaMode::~QSSGShaderKeyAlphaMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGShaderKeyAlphaModeD1Ev(QSSGShaderKeyAlphaMode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderKeyAlphaMode::QSSGShaderKeyAlphaMode(const
//      QSSGShaderKeyAlphaMode &other)
extern "C" Q_DECL_EXPORT
QSSGShaderKeyAlphaMode *ritual_ZN22QSSGShaderKeyAlphaModeC1ERKS_(
    const QSSGShaderKeyAlphaMode *other) {
  return new QSSGShaderKeyAlphaMode(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderKeyAlphaMode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderKeyAlphaMode() {
  return new QMetaType(QMetaType::fromType<QSSGShaderKeyAlphaMode>());
}
