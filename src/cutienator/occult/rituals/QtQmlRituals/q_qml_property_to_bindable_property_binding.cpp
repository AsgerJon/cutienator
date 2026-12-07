//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertytopropertybinding_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand, instances of templates of
//  the class: 2. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertytopropertybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlproperty.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertytopropertybinding_p.h>
#include <QtQml/private/qqmlanybinding_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/qqmlinfo.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmlpropertytopropertybinding.cpp, line 52, as _ZN29QQmlPropertyToPropertyBindingC1EP10QQmlEngineRK12QQmlProperty
inline QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(
        QQmlEngine *engine, const QQmlProperty &source)
    : engine(engine)
    , sourceObject(source.object())
    , sourcePropertyIndex(QQmlPropertyPrivate::get(source)->encodedIndex())
{
}

//  from ../qtdeclarative/src/qml/qml/qqmlpropertytopropertybinding.cpp, line 193, as _ZN37QQmlPropertyToBindablePropertyBindingC1EP10QQmlEngineRK12QQmlPropertyS4_PKN9QtPrivate21BindingFunctionVTableE
inline QQmlPropertyToBindablePropertyBinding::QQmlPropertyToBindablePropertyBinding(
        QQmlEngine *engine, const QQmlProperty &source, const QQmlProperty &target,
        const QtPrivate::BindingFunctionVTable *vtable)
    : QQmlPropertyBindingBase(target.object(), QQmlPropertyPrivate::propertyIndex(target),
                              target.propertyMetaType(), vtable, BindingKind::PropertyToProperty),
      m_binding(engine, source)
{
    errorCallBack = [](QPropertyBindingPrivate *that) {
        auto self = static_cast<QQmlPropertyToBindablePropertyBinding *>(that);
        if (self->m_binding.engine) {
            const auto error = self->bindingError();
            if (error.type() == QPropertyBindingError::BindingLoop) {
                qmlWarning(self->m_binding.sourceObject)
                        << QStringLiteral("Binding loop detected for property bound to ")
                        << self->propertyDataPtr;
            }
        }
    };
}
//  -----------------------------------------------------------------------

//  QQmlPropertyToBindablePropertyBinding::QQmlPropertyToBindablePropertyBind
//      ing(QQmlEngine *engine, const QQmlProperty &source, const
//      QQmlProperty &target, const QtPrivate::BindingFunctionVTable *vtable)
extern "C" Q_DECL_EXPORT
QQmlPropertyToBindablePropertyBinding *ritual_ZN37QQmlPropertyToBindablePropertyBindingC1EP10QQmlEngineRK12QQmlPropertyS4_PKN9QtPrivate21BindingFunctionVTableE(
    QQmlEngine *engine,
    const QQmlProperty *source,
    const QQmlProperty *target,
    const QtPrivate::BindingFunctionVTable *vtable) {
  return new QQmlPropertyToBindablePropertyBinding(
      engine,
      *source,
      *target,
      vtable);
}

//  QObject *QQmlPropertyToBindablePropertyBinding::source() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK37QQmlPropertyToBindablePropertyBinding6sourceEv(
    const QQmlPropertyToBindablePropertyBinding *self) {
  return self->source();
}

//  static bool QQmlPropertyToBindablePropertyBinding::update<
//      QQmlUnbindableToBindablePropertyBinding>(QMetaType metaType,
//      QUntypedPropertyData *dataPtr, void *f)
extern "C" Q_DECL_EXPORT
bool ritual_ZN37QQmlPropertyToBindablePropertyBinding6updateI39QQmlUnbindableToBindablePropertyBindingEEb9QMetaTypeP20QUntypedPropertyDataPv(
    const QMetaType *metaType,
    QUntypedPropertyData *dataPtr,
    void *f) {
  return QQmlPropertyToBindablePropertyBinding::update<QQmlUnbindableToBindablePropertyBinding>(
      *metaType, dataPtr, f);
}

//  static bool QQmlPropertyToBindablePropertyBinding::update<
//      QQmlBindableToBindablePropertyBinding>(QMetaType metaType,
//      QUntypedPropertyData *dataPtr, void *f)
extern "C" Q_DECL_EXPORT
bool ritual_ZN37QQmlPropertyToBindablePropertyBinding6updateI37QQmlBindableToBindablePropertyBindingEEb9QMetaTypeP20QUntypedPropertyDataPv(
    const QMetaType *metaType,
    QUntypedPropertyData *dataPtr,
    void *f) {
  return QQmlPropertyToBindablePropertyBinding::update<QQmlBindableToBindablePropertyBinding>(
      *metaType, dataPtr, f);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlPropertyToPropertyBinding
//      QQmlPropertyToBindablePropertyBinding::m_binding
extern "C" Q_DECL_EXPORT
QQmlPropertyToPropertyBinding *ritual_get_37QQmlPropertyToBindablePropertyBinding9m_binding(
    QQmlPropertyToBindablePropertyBinding *self) {
  return &self->m_binding;
}

//  writes the data member QQmlPropertyToPropertyBinding
//      QQmlPropertyToBindablePropertyBinding::m_binding
extern "C" Q_DECL_EXPORT
void ritual_set_37QQmlPropertyToBindablePropertyBinding9m_binding(
    QQmlPropertyToBindablePropertyBinding *self,
    const QQmlPropertyToPropertyBinding *value) {
  self->m_binding = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyToBindablePropertyBinding, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyToBindablePropertyBinding() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyToBindablePropertyBinding>());
}
