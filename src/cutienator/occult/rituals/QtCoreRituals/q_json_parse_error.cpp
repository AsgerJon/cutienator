//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonparseerror.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qjsonparseerror.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QString QJsonParseError::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QJsonParseError11errorStringEv(
    const QJsonParseError *self) {
  return new QString(self->errorString());
}

//  QJsonParseError::QJsonParseError()
extern "C" Q_DECL_EXPORT
QJsonParseError *ritual_ZN15QJsonParseErrorC1Ev() {
  return new QJsonParseError();
}

//  QJsonParseError::QJsonParseError(const QJsonParseError &other)
extern "C" Q_DECL_EXPORT
QJsonParseError *ritual_ZN15QJsonParseErrorC1ERKS_(
    const QJsonParseError *other) {
  return new QJsonParseError(*other);
}

//  QJsonParseError::~QJsonParseError()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QJsonParseErrorD1Ev(QJsonParseError *self) {
  delete self;
}

//  reads the data member std::conditional_t<6 < 7, int, qint64>
//      QJsonParseError::offset
extern "C" Q_DECL_EXPORT
std::conditional_t<6 < 7, int, qint64> ritual_get_15QJsonParseError6offset(
    QJsonParseError *self) {
  return self->offset;
}

//  writes the data member std::conditional_t<6 < 7, int, qint64>
//      QJsonParseError::offset
extern "C" Q_DECL_EXPORT
void ritual_set_15QJsonParseError6offset(
    QJsonParseError *self,
    std::conditional_t<6 < 7, int, qint64> value) {
  self->offset = value;
}

//  reads the data member ParseError QJsonParseError::error
extern "C" Q_DECL_EXPORT
QJsonParseError::ParseError ritual_get_15QJsonParseError5error(
    QJsonParseError *self) {
  return self->error;
}

//  writes the data member ParseError QJsonParseError::error
extern "C" Q_DECL_EXPORT
void ritual_set_15QJsonParseError5error(
    QJsonParseError *self,
    QJsonParseError::ParseError value) {
  self->error = value;
}

//  the QMetaType of QJsonParseError, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonParseError() {
  return new QMetaType(QMetaType::fromType<QJsonParseError>());
}
