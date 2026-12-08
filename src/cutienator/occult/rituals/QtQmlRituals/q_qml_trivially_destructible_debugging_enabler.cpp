//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmldebug.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#if QT_CONFIG(qml_debug)
#include <QtQml/QtQml>
#include <QtQml/qqmldebug.h>
#include <QtCore/qmetatype.h>

//  QQmlTriviallyDestructibleDebuggingEnabler::QQmlTriviallyDestructibleDebug
//      gingEnabler(bool printWarning)
extern "C" Q_DECL_EXPORT
QQmlTriviallyDestructibleDebuggingEnabler *ritual_ZN12_GLOBAL__N_141QQmlTriviallyDestructibleDebuggingEnablerC1Eb(
    bool printWarning) {
  return new QQmlTriviallyDestructibleDebuggingEnabler(printWarning);
}

//  QQmlTriviallyDestructibleDebuggingEnabler::QQmlTriviallyDestructibleDebug
//      gingEnabler(const QQmlTriviallyDestructibleDebuggingEnabler &other)
extern "C" Q_DECL_EXPORT
QQmlTriviallyDestructibleDebuggingEnabler *ritual_ZN12_GLOBAL__N_141QQmlTriviallyDestructibleDebuggingEnablerC1ERKS0_(
    const QQmlTriviallyDestructibleDebuggingEnabler *other) {
  return new QQmlTriviallyDestructibleDebuggingEnabler(*other);
}

//  QQmlTriviallyDestructibleDebuggingEnabler::~QQmlTriviallyDestructibleDebu
//      ggingEnabler()
extern "C" Q_DECL_EXPORT
void ritual_ZN12_GLOBAL__N_141QQmlTriviallyDestructibleDebuggingEnablerD1Ev(
    QQmlTriviallyDestructibleDebuggingEnabler *self) {
  delete self;
}

//  the QMetaType of QQmlTriviallyDestructibleDebuggingEnabler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTriviallyDestructibleDebuggingEnabler() {
  return new QMetaType(QMetaType::fromType<QQmlTriviallyDestructibleDebuggingEnabler>());
}

#endif  // QT_CONFIG(qml_debug)
