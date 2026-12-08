//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qprocess.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if defined(Q_OS_UNIX) || defined(Q_QDOC)
#include <QtCore/qprocess.h>
#include <QtCore/qmetatype.h>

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

//  QProcess::UnixProcessParameters::~UnixProcessParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QProcess21UnixProcessParametersD1Ev(
    QProcess::UnixProcessParameters *self) {
  delete self;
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
