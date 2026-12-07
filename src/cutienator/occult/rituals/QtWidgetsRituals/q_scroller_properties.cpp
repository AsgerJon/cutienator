//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qscrollerproperties.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: took out the constructor taking
//  QScrollerPropertiesPrivate &, which is private and which Qt's library
//  does not offer (undefined reference), and operator=, which is not
//  written, and their rows. Kept as it is when the generator runs again.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(scroller)
#if QT_CONFIG(scroller)
#include <QtWidgets/qscrollerproperties.h>
#include <QtCore/qvariant.h>

//  QScrollerProperties::QScrollerProperties()
extern "C" Q_DECL_EXPORT
QScrollerProperties *ritual_ZN19QScrollerPropertiesC1Ev() {
  return new QScrollerProperties();
}

//  QScrollerProperties::QScrollerProperties(const QScrollerProperties &sp)
extern "C" Q_DECL_EXPORT
QScrollerProperties *ritual_ZN19QScrollerPropertiesC1ERKS_(
    const QScrollerProperties *sp) {
  return new QScrollerProperties(*sp);
}

//  QScrollerProperties::~QScrollerProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScrollerPropertiesD1Ev(QScrollerProperties *self) {
  delete self;
}

//  bool QScrollerProperties::operator==(const QScrollerProperties &sp) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QScrollerPropertieseqERKS_(
    const QScrollerProperties *self,
    const QScrollerProperties *sp) {
  return self->operator==(*sp);
}

//  bool QScrollerProperties::operator!=(const QScrollerProperties &sp) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QScrollerPropertiesneERKS_(
    const QScrollerProperties *self,
    const QScrollerProperties *sp) {
  return self->operator!=(*sp);
}

//  void QScrollerProperties::setDefaultScrollerProperties(const
//      QScrollerProperties &sp)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScrollerProperties28setDefaultScrollerPropertiesERKS_(
    const QScrollerProperties *sp) {
  QScrollerProperties::setDefaultScrollerProperties(*sp);
}

//  void QScrollerProperties::unsetDefaultScrollerProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScrollerProperties30unsetDefaultScrollerPropertiesEv() {
  QScrollerProperties::unsetDefaultScrollerProperties();
}

//  QVariant QScrollerProperties::scrollMetric(ScrollMetric metric) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK19QScrollerProperties12scrollMetricENS_12ScrollMetricE(
    const QScrollerProperties *self,
    QScrollerProperties::ScrollMetric metric) {
  return new QVariant(self->scrollMetric(metric));
}

//  void QScrollerProperties::setScrollMetric(ScrollMetric metric, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScrollerProperties15setScrollMetricENS_12ScrollMetricERK8QVariant(
    QScrollerProperties *self,
    QScrollerProperties::ScrollMetric metric,
    const QVariant *value) {
  self->setScrollMetric(metric, *value);
}

#endif  // QT_CONFIG(scroller)
#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(scroller)
#if QT_CONFIG(scroller)

//  QScrollerProperties &QScrollerProperties::operator=(const
//      QScrollerProperties &sp)
extern "C" Q_DECL_EXPORT
QScrollerProperties *ritual_ZN19QScrollerPropertiesaSERKS_(
    QScrollerProperties *self,
    const QScrollerProperties *sp) {
  return &(self->operator=(*sp));
}

#endif  // QT_CONFIG(scroller)
#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(scroller)
#if QT_CONFIG(scroller)

//  the QMetaType of QScrollerProperties, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScrollerProperties() {
  return new QMetaType(QMetaType::fromType<QScrollerProperties>());
}

#endif  // QT_CONFIG(scroller)
#endif  // QT_CONFIG(scroller)
