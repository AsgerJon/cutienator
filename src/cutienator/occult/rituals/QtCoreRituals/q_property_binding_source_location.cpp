//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qproperty.h>
#include <QtCore/qmetatype.h>

//  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation()
extern "C" Q_DECL_EXPORT
QPropertyBindingSourceLocation *ritual_ZN30QPropertyBindingSourceLocationC1Ev() {
  return new QPropertyBindingSourceLocation();
}

#if defined(__cpp_lib_experimental_source_location)
//  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
//      std::experimental::source_location &cppLocation)
extern "C" Q_DECL_EXPORT
QPropertyBindingSourceLocation *ritual_ZN30QPropertyBindingSourceLocationC1ERKNSt12experimental15fundamentals_v215source_locationE(
    const std::experimental::source_location *cppLocation) {
  return new QPropertyBindingSourceLocation(*cppLocation);
}
#endif  // defined(__cpp_lib_experimental_source_location)

//  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
//      QPropertyBindingSourceLocation &other)
extern "C" Q_DECL_EXPORT
QPropertyBindingSourceLocation *ritual_ZN30QPropertyBindingSourceLocationC1ERKS_(
    const QPropertyBindingSourceLocation *other) {
  return new QPropertyBindingSourceLocation(*other);
}

//  QPropertyBindingSourceLocation::~QPropertyBindingSourceLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPropertyBindingSourceLocationD1Ev(
    QPropertyBindingSourceLocation *self) {
  delete self;
}

//  reads the data member const char *
//      QPropertyBindingSourceLocation::fileName
extern "C" Q_DECL_EXPORT
const char *ritual_get_30QPropertyBindingSourceLocation8fileName(
    QPropertyBindingSourceLocation *self) {
  return self->fileName;
}

//  writes the data member const char *
//      QPropertyBindingSourceLocation::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation8fileName(
    QPropertyBindingSourceLocation *self,
    const char *value) {
  self->fileName = value;
}

//  reads the data member const char *
//      QPropertyBindingSourceLocation::functionName
extern "C" Q_DECL_EXPORT
const char *ritual_get_30QPropertyBindingSourceLocation12functionName(
    QPropertyBindingSourceLocation *self) {
  return self->functionName;
}

//  writes the data member const char *
//      QPropertyBindingSourceLocation::functionName
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation12functionName(
    QPropertyBindingSourceLocation *self,
    const char *value) {
  self->functionName = value;
}

//  reads the data member quint32 QPropertyBindingSourceLocation::line
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QPropertyBindingSourceLocation4line(
    QPropertyBindingSourceLocation *self) {
  return self->line;
}

//  writes the data member quint32 QPropertyBindingSourceLocation::line
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation4line(
    QPropertyBindingSourceLocation *self,
    quint32 value) {
  self->line = value;
}

//  reads the data member quint32 QPropertyBindingSourceLocation::column
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QPropertyBindingSourceLocation6column(
    QPropertyBindingSourceLocation *self) {
  return self->column;
}

//  writes the data member quint32 QPropertyBindingSourceLocation::column
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyBindingSourceLocation6column(
    QPropertyBindingSourceLocation *self,
    quint32 value) {
  self->column = value;
}

//  the QMetaType of QPropertyBindingSourceLocation, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyBindingSourceLocation() {
  return new QMetaType(QMetaType::fromType<QPropertyBindingSourceLocation>());
}
