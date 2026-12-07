//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qprocess.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if QT_VERSION < QT_VERSION_CHECK(7,0,0)
#include <QtCore/qprocess.h>

//  QProcess::Use_setChildProcessModifier_Instead::Use_setChildProcessModifie
//      r_Instead()
extern "C" Q_DECL_EXPORT
QProcess::Use_setChildProcessModifier_Instead *ritual_ZN8QProcess35Use_setChildProcessModifier_InsteadC1Ev() {
  return new QProcess::Use_setChildProcessModifier_Instead();
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0)
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if QT_VERSION < QT_VERSION_CHECK(7,0,0)

//  QProcess::Use_setChildProcessModifier_Instead::~Use_setChildProcessModifi
//      er_Instead()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess35Use_setChildProcessModifier_InsteadD1Ev(
    QProcess::Use_setChildProcessModifier_Instead *self) {
  delete self;
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0)
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if QT_VERSION < QT_VERSION_CHECK(7,0,0)

//  the QMetaType of QProcess::Use_setChildProcessModifier_Instead, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcess_Use_setChildProcessModifier_Instead() {
  return new QMetaType(QMetaType::fromType<QProcess::Use_setChildProcessModifier_Instead>());
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7,0,0)
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
