//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlogging.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/qmetatype.h>

//  QMessageLogContext::QMessageLogContext()
extern "C" Q_DECL_EXPORT
QMessageLogContext *ritual_ZN18QMessageLogContextC1Ev() {
  return new QMessageLogContext();
}

//  QMessageLogContext::QMessageLogContext(const char *fileName, int
//      lineNumber, const char *functionName, const char *categoryName)
extern "C" Q_DECL_EXPORT
QMessageLogContext *ritual_ZN18QMessageLogContextC1EPKciS1_S1_(
    const char *fileName,
    int lineNumber,
    const char *functionName,
    const char *categoryName) {
  return new QMessageLogContext(
      fileName,
      lineNumber,
      functionName,
      categoryName);
}

//  reads the data member int QMessageLogContext::version
extern "C" Q_DECL_EXPORT
int ritual_get_18QMessageLogContext7version(QMessageLogContext *self) {
  return self->version;
}

//  writes the data member int QMessageLogContext::version
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext7version(
    QMessageLogContext *self,
    int value) {
  self->version = value;
}

//  reads the data member int QMessageLogContext::line
extern "C" Q_DECL_EXPORT
int ritual_get_18QMessageLogContext4line(QMessageLogContext *self) {
  return self->line;
}

//  writes the data member int QMessageLogContext::line
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext4line(
    QMessageLogContext *self,
    int value) {
  self->line = value;
}

//  reads the data member const char * QMessageLogContext::file
extern "C" Q_DECL_EXPORT
const char *ritual_get_18QMessageLogContext4file(QMessageLogContext *self) {
  return self->file;
}

//  writes the data member const char * QMessageLogContext::file
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext4file(
    QMessageLogContext *self,
    const char *value) {
  self->file = value;
}

//  reads the data member const char * QMessageLogContext::function
extern "C" Q_DECL_EXPORT
const char *ritual_get_18QMessageLogContext8function(
    QMessageLogContext *self) {
  return self->function;
}

//  writes the data member const char * QMessageLogContext::function
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext8function(
    QMessageLogContext *self,
    const char *value) {
  self->function = value;
}

//  reads the data member const char * QMessageLogContext::category
extern "C" Q_DECL_EXPORT
const char *ritual_get_18QMessageLogContext8category(
    QMessageLogContext *self) {
  return self->category;
}

//  writes the data member const char * QMessageLogContext::category
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext8category(
    QMessageLogContext *self,
    const char *value) {
  self->category = value;
}

//  the QMetaType of QMessageLogContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMessageLogContext() {
  return new QMetaType(QMetaType::fromType<QMessageLogContext>());
}
