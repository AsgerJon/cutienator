//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qbrush.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_gradient_stops and ritual_cute_gradient_set_stops,
//  written by hand on 2026-12-07 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <QtGui/QGradientStops>

//  QGradient::QGradient()
extern "C" Q_DECL_EXPORT
QGradient *ritual_ZN9QGradientC1Ev() {
  return new QGradient();
}

//  QGradient::QGradient(Preset a0)
extern "C" Q_DECL_EXPORT
QGradient *ritual_ZN9QGradientC1ENS_6PresetE(QGradient::Preset a0) {
  return new QGradient(a0);
}

//  QGradient::~QGradient()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradientD1Ev(QGradient *self) {
  delete self;
}

//  Type QGradient::type() const
extern "C" Q_DECL_EXPORT
QGradient::Type ritual_ZNK9QGradient4typeEv(const QGradient *self) {
  return self->type();
}

//  void QGradient::setSpread(Spread spread)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient9setSpreadENS_6SpreadE(
    QGradient *self,
    QGradient::Spread spread) {
  self->setSpread(spread);
}

//  Spread QGradient::spread() const
extern "C" Q_DECL_EXPORT
QGradient::Spread ritual_ZNK9QGradient6spreadEv(const QGradient *self) {
  return self->spread();
}

//  void QGradient::setColorAt(qreal pos, const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient10setColorAtEdRK6QColor(
    QGradient *self,
    qreal pos,
    const QColor *color) {
  self->setColorAt(pos, *color);
}

//  void QGradient::setStops(const QGradientStops &stops)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient8setStopsERK5QListISt4pairId6QColorEE(
    QGradient *self,
    const QGradientStops *stops) {
  self->setStops(*stops);
}

//  QGradientStops QGradient::stops() const
extern "C" Q_DECL_EXPORT
QGradientStops *ritual_ZNK9QGradient5stopsEv(const QGradient *self) {
  return new QGradientStops(self->stops());
}

//  CoordinateMode QGradient::coordinateMode() const
extern "C" Q_DECL_EXPORT
QGradient::CoordinateMode ritual_ZNK9QGradient14coordinateModeEv(
    const QGradient *self) {
  return self->coordinateMode();
}

//  void QGradient::setCoordinateMode(CoordinateMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient17setCoordinateModeENS_14CoordinateModeE(
    QGradient *self,
    QGradient::CoordinateMode mode) {
  self->setCoordinateMode(mode);
}

//  InterpolationMode QGradient::interpolationMode() const
extern "C" Q_DECL_EXPORT
QGradient::InterpolationMode ritual_ZNK9QGradient17interpolationModeEv(
    const QGradient *self) {
  return self->interpolationMode();
}

//  void QGradient::setInterpolationMode(InterpolationMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGradient20setInterpolationModeENS_17InterpolationModeE(
    QGradient *self,
    QGradient::InterpolationMode mode) {
  self->setInterpolationMode(mode);
}

//  bool QGradient::operator==(const QGradient &gradient) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QGradienteqERKS_(
    const QGradient *self,
    const QGradient *gradient) {
  return self->operator==(*gradient);
}

//  bool QGradient::operator!=(const QGradient &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QGradientneERKS_(
    const QGradient *self,
    const QGradient *other) {
  return self->operator!=(*other);
}

//  QList<QGradient>::QList()
extern "C" Q_DECL_EXPORT
QList<QGradient> *ritual_list_make_QGradient() {
  return new QList<QGradient>();
}

//  void QList<QGradient>::append(const QGradient &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGradient(
    QList<QGradient> *self,
    const QGradient *element) {
  self->append(*element);
}

//  qsizetype QList<QGradient>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGradient(const QList<QGradient> *self) {
  return self->size();
}

//  const QGradient &QList<QGradient>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGradient *ritual_list_at_QGradient(
    const QList<QGradient> *self,
    long long index) {
  return new QGradient(self->at(index));
}

//  QList<QGradient>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGradient(QList<QGradient> *self) {
  delete self;
}

//  a QGradientStops a ritual of QGradient gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGradient__QGradientStops(QGradientStops *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGradient::QGradient(const QGradient &other)
extern "C" Q_DECL_EXPORT
QGradient *ritual_ZN9QGradientC1ERKS_(const QGradient *other) {
  return new QGradient(*other);
}

//  reads the data member Type QGradient::m_type
extern "C" Q_DECL_EXPORT
QGradient::Type ritual_get_9QGradient6m_type(QGradient *self) {
  return self->m_type;
}

//  writes the data member Type QGradient::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_9QGradient6m_type(QGradient *self, QGradient::Type value) {
  self->m_type = value;
}

//  reads the data member Spread QGradient::m_spread
extern "C" Q_DECL_EXPORT
QGradient::Spread ritual_get_9QGradient8m_spread(QGradient *self) {
  return self->m_spread;
}

//  writes the data member Spread QGradient::m_spread
extern "C" Q_DECL_EXPORT
void ritual_set_9QGradient8m_spread(
    QGradient *self,
    QGradient::Spread value) {
  self->m_spread = value;
}

//  reads the data member QGradientData QGradient::m_data
extern "C" Q_DECL_EXPORT
QGradient::QGradientData *ritual_get_9QGradient6m_data(QGradient *self) {
  return &self->m_data;
}

//  writes the data member QGradientData QGradient::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_9QGradient6m_data(
    QGradient *self,
    const QGradient::QGradientData *value) {
  self->m_data = *value;
}

//  reads the data member CoordinateMode QGradient::m_coordinateMode
extern "C" Q_DECL_EXPORT
QGradient::CoordinateMode ritual_get_9QGradient16m_coordinateMode(
    QGradient *self) {
  return self->m_coordinateMode;
}

//  writes the data member CoordinateMode QGradient::m_coordinateMode
extern "C" Q_DECL_EXPORT
void ritual_set_9QGradient16m_coordinateMode(
    QGradient *self,
    QGradient::CoordinateMode value) {
  self->m_coordinateMode = value;
}

//  reads the data member InterpolationMode QGradient::m_interpolationMode
extern "C" Q_DECL_EXPORT
QGradient::InterpolationMode ritual_get_9QGradient19m_interpolationMode(
    QGradient *self) {
  return self->m_interpolationMode;
}

//  writes the data member InterpolationMode QGradient::m_interpolationMode
extern "C" Q_DECL_EXPORT
void ritual_set_9QGradient19m_interpolationMode(
    QGradient *self,
    QGradient::InterpolationMode value) {
  self->m_interpolationMode = value;
}

//  Written by hand on 2026-12-07, for QGradient.stops: the stops Qt's
//  'QGradientStops QGradient::stops() const' gives, laid out in two
//  lists Python made, the position of each stop in 'positions' and its
//  color in 'colors', in Qt's order. Qt's QGradientStop is a
//  std::pair<qreal, QColor>, which no cute QList holds, so Python pairs
//  the two lists up again.
extern "C" Q_DECL_EXPORT
void ritual_cute_gradient_stops(
    const QGradient *self,
    QList<qreal> *positions,
    QList<QColor> *colors) {
  const QGradientStops stops = self->stops();
  positions->clear();
  colors->clear();
  positions->reserve(stops.size());
  colors->reserve(stops.size());
  for (const QGradientStop &stop : stops) {
    positions->append(stop.first);
    colors->append(stop.second);
  }
}

//  Written by hand on 2026-12-07, for QGradient.setStops: Qt's
//  'void QGradient::setStops(const QGradientStops &stops)', handed the
//  QGradientStops made here of two lists of one size Python made, the
//  position of each stop in 'positions' and its color in 'colors'.
extern "C" Q_DECL_EXPORT
void ritual_cute_gradient_set_stops(
    QGradient *self,
    const QList<qreal> *positions,
    const QList<QColor> *colors) {
  const qsizetype count = qMin(positions->size(), colors->size());
  QGradientStops stops;
  stops.reserve(count);
  for (qsizetype index = 0; index < count; ++index) {
    stops.append(QGradientStop(positions->at(index), colors->at(index)));
  }
  self->setStops(stops);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGradient, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGradient() {
  return new QMetaType(QMetaType::fromType<QGradient>());
}

//  the meta-object moc wrote for QGradient, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGradient() {
  return &QGradient::staticMetaObject;
}

//  the QMetaType of QList<QGradient>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGradient() {
  return new QMetaType(QMetaType::fromType<QList<QGradient>>());
}

//  the QMetaSequence of QList<QGradient>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGradient() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGradient>>());
}
