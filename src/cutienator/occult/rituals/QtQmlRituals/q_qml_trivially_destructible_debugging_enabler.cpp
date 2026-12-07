//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmldebug.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#if QT_CONFIG(qml_debug)
#include <QtQml/QtQml>
#include <QtQml/qqmldebug.h>

//  QQmlTriviallyDestructibleDebuggingEnabler::QQmlTriviallyDestructibleDebug
//      gingEnabler(bool printWarning)
extern "C" Q_DECL_EXPORT
QQmlTriviallyDestructibleDebuggingEnabler *ritual_ZN12_GLOBAL__N_141QQmlTriviallyDestructibleDebuggingEnablerC1Eb(
    bool printWarning) {
  return new QQmlTriviallyDestructibleDebuggingEnabler(printWarning);
}

//  QQmlTriviallyDestructibleDebuggingEnabler::~QQmlTriviallyDestructibleDebu
//      ggingEnabler()
extern "C" Q_DECL_EXPORT
void ritual_ZN12_GLOBAL__N_141QQmlTriviallyDestructibleDebuggingEnablerD1Ev(
    QQmlTriviallyDestructibleDebuggingEnabler *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)

//  QQmlTriviallyDestructibleDebuggingEnabler::QQmlTriviallyDestructibleDebug
//      gingEnabler(const QQmlTriviallyDestructibleDebuggingEnabler &other)
extern "C" Q_DECL_EXPORT
QQmlTriviallyDestructibleDebuggingEnabler *ritual_ZN12_GLOBAL__N_141QQmlTriviallyDestructibleDebuggingEnablerC1ERKS0_(
    const QQmlTriviallyDestructibleDebuggingEnabler *other) {
  return new QQmlTriviallyDestructibleDebuggingEnabler(*other);
}

#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_debug)

//  the QMetaType of QQmlTriviallyDestructibleDebuggingEnabler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTriviallyDestructibleDebuggingEnabler() {
  return new QMetaType(QMetaType::fromType<QQmlTriviallyDestructibleDebuggingEnabler>());
}

#endif  // QT_CONFIG(qml_debug)
