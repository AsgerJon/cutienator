//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldebugtranslationprotocol_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_debug)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldebugtranslationprotocol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlDebugTranslation::QmlState::QmlState()
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::QmlState *ritual_ZN20QQmlDebugTranslation8QmlStateC1Ev() {
  return new QQmlDebugTranslation::QmlState();
}

//  QDataStream &operator>>(QDataStream &stream, QmlState &qmlState)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationrsER11QDataStreamRNS_8QmlStateE(
    QDataStream *stream,
    QQmlDebugTranslation::QmlState *qmlState) {
  return &(operator>>(*stream, *qmlState));
}

//  QDataStream &operator<<(QDataStream &stream, const QmlState &qmlState)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN20QQmlDebugTranslationlsER11QDataStreamRKNS_8QmlStateE(
    QDataStream *stream,
    const QQmlDebugTranslation::QmlState *qmlState) {
  return &(operator<<(*stream, *qmlState));
}

//  QQmlDebugTranslation::QmlState::~QmlState()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlDebugTranslation8QmlStateD1Ev(
    QQmlDebugTranslation::QmlState *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)
#include <QtCore/qstring.h>

//  QQmlDebugTranslation::QmlState::QmlState(const
//      QQmlDebugTranslation::QmlState &other)
extern "C" Q_DECL_EXPORT
QQmlDebugTranslation::QmlState *ritual_ZN20QQmlDebugTranslation8QmlStateC1ERKS0_(
    const QQmlDebugTranslation::QmlState *other) {
  return new QQmlDebugTranslation::QmlState(*other);
}

//  reads the data member QString QQmlDebugTranslation::QmlState::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlDebugTranslation8QmlState4name(
    QQmlDebugTranslation::QmlState *self) {
  return new QString(self->name);
}

//  writes the data member QString QQmlDebugTranslation::QmlState::name
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDebugTranslation8QmlState4name(
    QQmlDebugTranslation::QmlState *self,
    const QString *value) {
  self->name = *value;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_debug)

//  the QMetaType of QQmlDebugTranslation::QmlState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDebugTranslation_QmlState() {
  return new QMetaType(QMetaType::fromType<QQmlDebugTranslation::QmlState>());
}

#endif  // QT_CONFIG(qml_debug)
