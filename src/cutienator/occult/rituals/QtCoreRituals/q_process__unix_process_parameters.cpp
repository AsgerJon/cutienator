//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qprocess.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if defined(Q_OS_UNIX) || defined(Q_QDOC)
#include <QtCore/qprocess.h>

//  QProcess::UnixProcessParameters::~UnixProcessParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess21UnixProcessParametersD1Ev(
    QProcess::UnixProcessParameters *self) {
  delete self;
}

#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if defined(Q_OS_UNIX) || defined(Q_QDOC)

//  QProcess::UnixProcessParameters::UnixProcessParameters()
extern "C" Q_DECL_EXPORT
QProcess::UnixProcessParameters *ritual_ZN8QProcess21UnixProcessParametersC1Ev() {
  return new QProcess::UnixProcessParameters();
}

//  QProcess::UnixProcessParameters::UnixProcessParameters(const
//      QProcess::UnixProcessParameters &other)
extern "C" Q_DECL_EXPORT
QProcess::UnixProcessParameters *ritual_ZN8QProcess21UnixProcessParametersC1ERKS0_(
    const QProcess::UnixProcessParameters *other) {
  return new QProcess::UnixProcessParameters(*other);
}

//  reads the data member UnixProcessFlags
//      QProcess::UnixProcessParameters::flags
extern "C" Q_DECL_EXPORT
int ritual_get_8QProcess21UnixProcessParameters5flags(
    QProcess::UnixProcessParameters *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member UnixProcessFlags
//      QProcess::UnixProcessParameters::flags
extern "C" Q_DECL_EXPORT
void ritual_set_8QProcess21UnixProcessParameters5flags(
    QProcess::UnixProcessParameters *self,
    int value) {
  self->flags = QFlags<QProcess::UnixProcessFlag>::fromInt(value);
}

//  reads the data member int
//      QProcess::UnixProcessParameters::lowestFileDescriptorToClose
extern "C" Q_DECL_EXPORT
int ritual_get_8QProcess21UnixProcessParameters27lowestFileDescriptorToClose(
    QProcess::UnixProcessParameters *self) {
  return self->lowestFileDescriptorToClose;
}

//  writes the data member int
//      QProcess::UnixProcessParameters::lowestFileDescriptorToClose
extern "C" Q_DECL_EXPORT
void ritual_set_8QProcess21UnixProcessParameters27lowestFileDescriptorToClose(
    QProcess::UnixProcessParameters *self,
    int value) {
  self->lowestFileDescriptorToClose = value;
}

#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)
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
#if defined(Q_OS_UNIX) || defined(Q_QDOC)

//  the QMetaType of QProcess::UnixProcessParameters, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcess_UnixProcessParameters() {
  return new QMetaType(QMetaType::fromType<QProcess::UnixProcessParameters>());
}

#endif  // defined(Q_OS_UNIX) || defined(Q_QDOC)
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
