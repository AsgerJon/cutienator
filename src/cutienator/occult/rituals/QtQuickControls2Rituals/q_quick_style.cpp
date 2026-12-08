//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickControls2/qquickstyle.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickControls2/QtQuickControls2>
#include <QtQuickControls2/qquickstyle.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QString QQuickStyle::name()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QQuickStyle4nameEv() {
  return new QString(QQuickStyle::name());
}

//  void QQuickStyle::setStyle(const QString &style)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickStyle8setStyleERK7QString(const QString *style) {
  QQuickStyle::setStyle(*style);
}

//  void QQuickStyle::setFallbackStyle(const QString &style)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickStyle16setFallbackStyleERK7QString(
    const QString *style) {
  QQuickStyle::setFallbackStyle(*style);
}

//  QQuickStyle::QQuickStyle()
extern "C" Q_DECL_EXPORT
QQuickStyle *ritual_ZN11QQuickStyleC1Ev() {
  return new QQuickStyle();
}

//  QQuickStyle::QQuickStyle(const QQuickStyle &other)
extern "C" Q_DECL_EXPORT
QQuickStyle *ritual_ZN11QQuickStyleC1ERKS_(const QQuickStyle *other) {
  return new QQuickStyle(*other);
}

//  QQuickStyle::~QQuickStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickStyleD1Ev(QQuickStyle *self) {
  delete self;
}

//  the QMetaType of QQuickStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStyle() {
  return new QMetaType(QMetaType::fromType<QQuickStyle>());
}
